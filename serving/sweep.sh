#!/usr/bin/env bash
# Sweep server configurations x concurrency on the DGX Spark and write one CSV, then summarise it.
#
#   serving/sweep.sh <repos_dir>                      # 4B: bf16, bf16+MTP1, bf16+MTP2, fp8, fp8+MTP1
#   MODELS="Qwen/Qwen3.5-9B RedHatAI/Qwen3.5-9B-FP8-dynamic" serving/sweep.sh <repos_dir>
#   CONFIGS="0 1" LEVELS=1,32,128,256 WINDOW=60 serving/sweep.sh <repos_dir>   # quicker
#
# Requests are built from the development repositories only. About 20 min per (model, MTP) pair at the defaults.
set -uo pipefail
REPOS=${1:?usage: serving/sweep.sh <repos_dir>}
HERE=$(cd "$(dirname "$0")" && pwd)
MODELS=${MODELS:-"Qwen/Qwen3.5-4B RedHatAI/Qwen3.5-4B-FP8-dynamic"}
CONFIGS=${CONFIGS:-"0 1 2"}                 # MTP draft tokens per run (0 = off)
LEVELS=${LEVELS:-1,8,16,32,64,128,192,256,384,512}
WINDOW=${WINDOW:-90}
OUT=${OUT:-$HERE/results/sweep_$(date +%Y%m%d_%H%M).csv}
mkdir -p "$(dirname "$OUT")"

for model in $MODELS; do
  for mtp in $CONFIGS; do
    label="$(basename "$model")-mtp$mtp"
    echo "=== $label"
    # max-num-seqs at the top level so the server never caps the sweep
    if ! MODEL="$model" MTP="$mtp" MAX_NUM_SEQS=512 "$HERE/serve_vllm.sh"; then
      echo "$label: server failed to start, skipped"; continue
    fi
    python3 "$HERE/bench_concurrency.py" "$REPOS" --server http://127.0.0.1:${PORT:-8000} --label "$label" \
      --levels "$LEVELS" --window "$WINDOW" --out "$OUT" || echo "$label: bench failed"
    docker logs "${NAME:-archview-vllm}" > "${OUT%.csv}_$label.log" 2>&1
  done
done
"$HERE/serve_vllm.sh" stop
python3 "$HERE/summarize_sweep.py" "$OUT"
