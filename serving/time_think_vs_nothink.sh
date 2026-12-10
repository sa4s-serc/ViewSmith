#!/usr/bin/env bash
# Timing run with thinking off, then with thinking on, for the same repositories and the 4 models.
#   serving/time_think_vs_nothink.sh <key> [key ...]
#   THINK_OUT=<existing timing dir> resumes an earlier thinking-on run (finished extractions are reused).
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd)
ARCHVIEW_THINKING=off OUT=${NOTHINK_OUT:-$HERE/../runs/timing_nothink_$(date +%Y%m%d_%H%M)} "$HERE/time_models.sh" "$@"
ARCHVIEW_THINKING=on OUT=${THINK_OUT:-$HERE/../runs/timing_think_$(date +%Y%m%d_%H%M)} "$HERE/time_models.sh" "$@"
