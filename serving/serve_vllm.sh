#!/usr/bin/env bash
# Start vLLM on a DGX Spark (GB10, sm_121, 128 GB unified memory) for ViewSmith.
#
#   serving/serve_vllm.sh                    # Qwen3.5-4B BF16, no MTP, port 8000
#   MODEL=Qwen/Qwen3.5-9B serving/serve_vllm.sh
#   MODEL=RedHatAI/Qwen3.5-4B-FP8-dynamic serving/serve_vllm.sh
#   MTP=1 serving/serve_vllm.sh              # MTP speculative decoding, 1 draft token
#   serving/serve_vllm.sh stop
#
# Every knob is an environment variable (defaults below); the reasons are in serving/README.md.
#
# Isolation (shared machine): everything this writes stays under $WORK (default: the folder above serving/):
# models in $WORK/cache/hf, compile caches in $WORK/cache/{vllm,triton,flashinfer,home}. The container runs as the
# calling user (no root-owned files), the port is bound to 127.0.0.1 only, nothing is installed on the host, no
# sudo. The only shared things used are Docker, the GPU and the existing image $IMAGE (read-only).
set -euo pipefail
WORK=${WORK:-$(cd "$(dirname "$0")/.." && pwd)}
CACHE=$WORK/cache

# NGC vLLM 26.11 (vLLM 0.33): the first image with all four experiment models (K2HorizonForCausalLM and
# BailingMoeV3ForCausalLM need vLLM >= 0.31; Qwen3.5 >= 0.17). Fallback for Qwen3.5 only: ccbench/vllm:26.04-tf5.9 (0.19).
IMAGE=${IMAGE:-nvcr.io/nvidia/vllm:26.11-py3}
THINKING=${THINKING:-off}                         # the experiment runs with thinking off (2026-11-26); on|off
[[ "$THINKING" == on ]] && THINK_JSON=true || THINK_JSON=false
EFFORT=${EFFORT:-high}                            # K2-Horizon reasoning_effort; with thinking off llm.py sends an empty, closed think block
MODEL=${MODEL:-Qwen/Qwen3.5-4B}
NAME=${NAME:-archview-vllm}
PORT=${PORT:-8000}
MAX_MODEL_LEN=${MAX_MODEL_LEN:-65536}             # largest prompt seen on dev is ~27k; 64k leaves room for test repos
MAX_NUM_SEQS=${MAX_NUM_SEQS:-256}                 # decode batch; pick from the sweep (serving/sweep.sh)
MAX_BATCHED_TOKENS=${MAX_BATCHED_TOKENS:-16384}   # >8192 favours throughput (prefill chunks)
GPU_UTIL=${GPU_UTIL:-0.75}                        # fraction of the 128 GB *shared* pool; 1.0 starves the OS and other users
MTP=${MTP:-0}                                     # draft tokens for MTP speculative decoding; 0 = off
EXTRA=${EXTRA:-}                                  # anything else, e.g. "--async-scheduling"

if [[ "${1:-}" == "stop" ]]; then docker rm -f "$NAME" >/dev/null 2>&1 || true; exit 0; fi

args=(
  "$MODEL"
  --served-model-name "$MODEL"
  --host 0.0.0.0 --port 8000
  --dtype auto
  --max-model-len "$MAX_MODEL_LEN"               # prompt (<= ~27k on dev) + answer (+ 16k thinking budget if on)
  --max-num-seqs "$MAX_NUM_SEQS"
  --max-num-batched-tokens "$MAX_BATCHED_TOKENS"
  --max-cudagraph-capture-size "$(( MAX_NUM_SEQS < 512 ? MAX_NUM_SEQS : 512 ))"  # vllm#34571: graphs > Mamba cache
  --gpu-memory-utilization "$GPU_UTIL"
  --enable-prefix-caching                          # shared system prompt; step C/E think->JSON reuse the prefix
  --generation-config vllm                         # ignore generation_config.json defaults; client pins sampling
  --structured-outputs-config.backend xgrammar     # JSON schema applies to the answer, after the reasoning
)
# Per model family: chat-template thinking switch ($THINKING; llm.py also sends it with every request, set by
# ARCHVIEW_THINKING, default off; the two must agree), the reasoning parser that moves any thinking into
# reasoning_content, and the tool-call parser
# that matches the model's chat template. Values from each model card / vLLM recipe.
case "$MODEL" in
  *Qwen3.5*)
    args+=(--language-model-only                   # Qwen3.5 ships a vision encoder: skip it, more KV cache
           --default-chat-template-kwargs "{\"enable_thinking\": $THINK_JSON}"
           --reasoning-parser qwen3 --enable-auto-tool-choice --tool-call-parser qwen3_coder) ;;
  *K2-Horizon*)
    args+=(--trust-remote-code                     # custom config/tokenizer code in the official repo
           --default-chat-template-kwargs "{\"reasoning_effort\": \"$EFFORT\"}"
           --reasoning-parser k2_horizon --enable-auto-tool-choice --tool-call-parser k2_horizon) ;;
  *Ling-3*)
    args+=(--trust-remote-code --mamba-cache-mode align   # hybrid linear attention, as in the model card
           --default-chat-template-kwargs "{\"enable_thinking\": $THINK_JSON}"
           --reasoning-parser ling3 --enable-auto-tool-choice --tool-call-parser ling3) ;;
  *) echo "unknown model family: $MODEL (add a case for its thinking switch and parsers)"; exit 1 ;;
esac
if [[ "$MTP" != "0" ]]; then
  [[ "$MODEL" == *Qwen3.5* ]] || { echo "MTP heads ship only with Qwen3.5 here"; exit 1; }
  args+=(--speculative-config "{\"method\":\"mtp\",\"num_speculative_tokens\":$MTP}")
fi
# shellcheck disable=SC2206
args+=($EXTRA)

docker rm -f "$NAME" >/dev/null 2>&1 || true
# Wait until the GPU has no compute processes left (a just-stopped server can still hold it; starting too early
# made the engine fail with "No CUDA runtime is found").
for _ in $(seq 1 60); do
  [[ -z "$(nvidia-smi --query-compute-apps=pid --format=csv,noheader 2>/dev/null)" ]] && break; sleep 2
done
mkdir -p "$CACHE"/{hf,vllm,triton,flashinfer,home}

# --ipc=host is NVIDIA's recommended setting for vLLM (shared memory between its processes); it shares the host IPC
# namespace but writes nothing outside $CACHE.
docker run -d --name "$NAME" --label project=archview-slm --gpus all --ipc=host \
  --user "$(id -u):$(id -g)" \
  --ulimit memlock=-1 --ulimit stack=67108864 --shm-size=16g \
  -p "127.0.0.1:$PORT:8000" \
  -v "$CACHE:/cache" \
  -e HOME=/cache/home -e XDG_CACHE_HOME=/cache/home/.cache \
  -e HF_HOME=/cache/hf -e HF_TOKEN="${HF_TOKEN:-}" -e HF_HUB_OFFLINE="${HF_HUB_OFFLINE:-1}" \
  -e VLLM_CACHE_ROOT=/cache/vllm -e TRITON_CACHE_DIR=/cache/triton \
  -e FLASHINFER_WORKSPACE_BASE=/cache/flashinfer -e TORCHINDUCTOR_CACHE_DIR=/cache/vllm/inductor \
  -e VLLM_ENGINE_READY_TIMEOUT_S=1800 \
  "$IMAGE" vllm serve "${args[@]}" >/dev/null

echo "waiting for $MODEL (MTP=$MTP) on :$PORT ..."
for _ in $(seq 1 360); do
  if curl -sf "http://127.0.0.1:$PORT/v1/models" >/dev/null; then echo "ready"; exit 0; fi
  if ! docker ps -q -f name="^${NAME}$" | grep -q .; then docker logs --tail 80 "$NAME"; exit 1; fi
  sleep 5
done
echo "timed out; last log lines:"; docker logs --tail 80 "$NAME"; exit 1
