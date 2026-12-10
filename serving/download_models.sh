#!/usr/bin/env bash
# Download the Qwen3.5 checkpoints into $WORK/cache/hf only (never the shared ~/.cache/huggingface), as the calling
# user, inside the existing vLLM image (nothing installed on the host). Resumable: re-run to finish a download.
#   serving/download_models.sh [repo ...]      default: 4B, 4B-FP8, 9B, 9B-FP8
set -euo pipefail
WORK=${WORK:-$(cd "$(dirname "$0")/.." && pwd)}
IMAGE=${IMAGE:-ccbench/vllm:26.04-tf5.9}
mkdir -p "$WORK/cache/hf" "$WORK/cache/home" "$WORK/serving/results"
docker run --rm --name archview-download --label project=archview-slm --user "$(id -u):$(id -g)" \
  -v "$WORK/cache:/cache" -v "$WORK/serving:/w:ro" \
  -e HOME=/cache/home -e HF_HOME=/cache/hf -e HF_TOKEN="${HF_TOKEN:-}" \
  "$IMAGE" python3 /w/download_models.py "$@"
