#!/usr/bin/env bash
# Timing run: the full pipeline (prepare + steps A-G) on a few dev repositories, once per model, one model at a time,
# thinking as ARCHVIEW_THINKING says (default off). Records wall time, generated/prompt tokens (vLLM /metrics) and per-repository stats, so the time for
# the 38 dev and 299 test repositories can be extrapolated. ARCHVIEW_THINKING=on gives the thinking run
# (K2-Horizon has no off switch: with thinking off its answer starts after an empty, closed think block). OUT=<existing run dir> resumes it.
#
#   serving/time_models.sh <key> [key ...]
#   MODELS="Qwen/Qwen3.5-4B" serving/time_models.sh OpenPSD_modelbank
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); WORK=$(cd "$HERE/.." && pwd)
MODELS=${MODELS:-"inclusionAI/Ling-3.0-tiny Qwen/Qwen3.5-4B IFM/K2-Horizon-7B Qwen/Qwen3.5-9B"}
MAX_INFLIGHT=${MAX_INFLIGHT:-256}
OUT=${OUT:-$WORK/runs/timing_$(date +%Y%m%d_%H%M)}
mkdir -p "$OUT"
metric() { curl -s http://127.0.0.1:${PORT:-8000}/metrics | awk -v n="$1" '$1 ~ "^"n"(_total)?({|$)" {s+=$2} END {printf "%d", s}'; }

for model in $MODELS; do
  case "${ARCHVIEW_THINKING:-off}" in on|1|true|yes) mode=think;; *) mode=nothink;; esac
  tag=$(basename "$model" | tr 'A-Z.' 'a-z-')-bf16-$mode
  echo "=== $model ($tag)"
  if ! MODEL="$model" MAX_NUM_SEQS=$MAX_INFLIGHT "$HERE/serve_vllm.sh" > "$OUT/$tag.serve.log" 2>&1; then
    echo "$tag: server failed"; tail -5 "$OUT/$tag.serve.log"; continue
  fi
  g0=$(metric vllm:generation_tokens); p0=$(metric vllm:prompt_tokens); t0=$(date +%s)
  (cd "$WORK" && python3 -m viewsmith.batch data/repos_clean data/specs "$OUT/$tag/prepared" "$OUT/$tag/c" \
      "$OUT/$tag/out" "$@" --server http://127.0.0.1:${PORT:-8000} --model-tag "$tag" \
      --repo-workers $# --chunk-workers $MAX_INFLIGHT --max-inflight "$MAX_INFLIGHT") > "$OUT/$tag.batch.log" 2>&1
  t1=$(date +%s); g1=$(metric vllm:generation_tokens); p1=$(metric vllm:prompt_tokens)
  echo "{\"model\": \"$model\", \"tag\": \"$tag\", \"repos\": $#, \"wall_s\": $((t1 - t0)), \"gen_tokens\": $((g1 - g0)), \"prompt_tokens\": $((p1 - p0))}" | tee -a "$OUT/summary.jsonl"
  grep -c '"error"' "$OUT/$tag/out/batch_log.jsonl" 2>/dev/null | sed "s/^/$tag repos with errors: /"
  docker logs archview-vllm > "$OUT/$tag.vllm.log" 2>&1
  "$HERE/serve_vllm.sh" stop
done
echo "results in $OUT"
