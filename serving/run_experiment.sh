#!/usr/bin/env bash
# The experiment, run once: for each model, ViewSmith (viewsmith.batch) and the ArchView baseline
# (baselines.archview_step0) over every repository of the dataset (dev + test), thinking off, one model at a time.
#
#   serving/run_experiment.sh                 # all four models
#   MODELS="Qwen/Qwen3.5-4B" serving/run_experiment.sh
#   RESUME=1 OUT=runs/experiment_<date> serving/run_experiment.sh   # continue an interrupted run
#   ALLOW_CHANGE=1 (with RESUME=1): the baseline resumes with changed code (--allow-change; give the reason in the commit)
#   PARTS=slm ... / PARTS=baseline ...   # one part only (default both): all ViewSmith first, the baselines after
#   SAMPLE=dataset/split/sample.json ...  # only the paper's stratified sample of 100 (a subset of keys.txt)
#
# Before any model call it runs the environment check (viewsmith.doctor --server) and stops if it fails. Each
# output folder gets run_manifest.json (code hash, environment, server, settings); a resume with other code or another
# call identity is refused. For each model, ViewSmith runs first, then the baseline, each alone on the server. (Run
# together, 2026-11-27, the baseline's 20-60k-token summary prompts filled the KV cache and every decode step read
# them: generation fell to ~217 tok/s overall, ~1.7 tok/s per request, against ~650 for ViewSmith alone.)
#
# Everything is kept in $OUT:
#   run.log                      this script's output          env/   code version, both venvs, GPU, image, tools
#   keys.txt, summary.jsonl      repositories; per part exit and wall time, per model server tokens and wall time
#   <tag>/slm/{prepared,c,out}   ViewSmith outputs           <tag>/baseline   baseline outputs
#   <tag>/{slm,baseline}/calls.jsonl.gz   every model request and its full answer (ARCHVIEW_CALL_LOG)
#   <tag>.{serve,doctor,slm,baseline}.log   <tag>.vllm.log (streamed while serving)
#   <tag>.gpu.csv   GPU use every 15 s   <tag>.load.tsv   server running/waiting requests, KV cache, tokens every 15 s
#   <tag>.metrics.{start,end}.<session>.prom   vLLM /metrics at start and end (logs are appended on a resume)
set -uo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); WORK=$(cd "$HERE/.." && pwd)
MODELS=${MODELS:-"Qwen/Qwen3.5-4B Qwen/Qwen3.5-9B IFM/K2-Horizon-7B inclusionAI/Ling-3.0-tiny"}
PY=${PY:-$WORK/.venv/bin/python}                                  # pipeline + evaluation packages
export ARCHVIEW_DIAGRAMS_PYTHON=${ARCHVIEW_DIAGRAMS_PYTHON:-$WORK/.venv/bin/python}
export ARCHVIEW_BASELINE_PYTHON=${ARCHVIEW_BASELINE_PYTHON:-$WORK/.venv-baseline/bin/python}  # CodeToDiagram's venv
export ARCHVIEW_THINKING=off
export PATH=$WORK/tools/bin:$PATH                                 # PlantUML 1.2026.9 (tools/plantuml.jar), not the system one
# Concurrency per model (sweep of 2026-11-26, BF16, thinking off, MTP off): generation throughput from vLLM's own log
# over each level (the sweep CSV's 60 s windows under-read levels >= 128) keeps rising past 64 and levels off at
# ~650 tok/s from 128-192 (Qwen3.5-4B), ~370 from 192-256 (Qwen3.5-9B), ~1,200 from 192-256 (Ling-3.0-tiny), ~430 at
# 256 (K2-Horizon-7B). The server's decode batch is the same number. MAX_INFLIGHT=N overrides all. MTP stays off:
# vLLM 0.33 rejects min_p (sent on every thinking-off call) with speculative decoding at temperature > 0.
inflight_for() { case "$1" in *Qwen3.5-4B*) echo 128 ;; *) echo 192 ;; esac; }
CHUNK_WORKERS=${CHUNK_WORKERS:-16}
SEED=${SEED:-20261108}
PORT=${PORT:-8000}
SERVER=http://127.0.0.1:$PORT
OUT=${OUT:-$WORK/runs/experiment_$(date +%Y%m%d_%H%M)}
# Every model does all of its own work from nothing: prepare (fact extraction), steps A-G, and both baseline stages,
# in $OUT/<tag>. Nothing is taken from an earlier run or another model. A non-empty $OUT is refused unless RESUME=1
# (continuing this same run after an interruption; the drivers then also refuse other code, model or settings).
if [[ -d "$OUT" && -n "$(ls -A "$OUT" 2>/dev/null)" && "${RESUME:-0}" != 1 ]]; then
  echo "$OUT is not empty: refusing to start on earlier outputs (RESUME=1 to continue this same run)"; exit 1
fi
SESSION=$(date +%Y%m%d_%H%M%S)   # each start or resume keeps its own environment record
mkdir -p "$OUT/env/$SESSION"
exec > >(tee -a "$OUT/run.log") 2>&1   # everything this script prints is also kept
echo "run started $(date '+%F %T %z') on $(hostname); OUT=$OUT"
# the environment of this session: what ran, with what
{ cat "$WORK/CODE_VERSION" 2>/dev/null; git -C "$WORK" rev-parse HEAD 2>/dev/null; } > "$OUT/env/$SESSION/code_version.txt"
cp "$0" "$OUT/env/$SESSION/run_experiment.sh"; cp "$HERE/serve_vllm.sh" "$OUT/env/$SESSION/"
"$PY" -m pip freeze > "$OUT/env/$SESSION/pip_freeze_pipeline.txt" 2>&1
"$ARCHVIEW_BASELINE_PYTHON" -m pip freeze > "$OUT/env/$SESSION/pip_freeze_baseline.txt" 2>&1
nvidia-smi -q > "$OUT/env/$SESSION/nvidia-smi.txt" 2>&1
docker image inspect "${IMAGE:-nvcr.io/nvidia/vllm:26.11-py3}" --format '{{.Id}} {{.RepoDigests}}' > "$OUT/env/$SESSION/vllm_image.txt" 2>&1
{ uname -a; dot -V 2>&1; plantuml -version 2>&1 | head -1; java -version 2>&1 | head -1; "$PY" -V; } > "$OUT/env/$SESSION/tools.txt" 2>&1
# the repositories: the split's dev + test keys that have a repository (329); both systems run exactly these
PARTS=${PARTS:-"slm baseline"}
KEYS=${KEYS:-}  # set only for a smoke test of this script on a few repositories
DOCTOR_KEYS=(); [[ -n "$KEYS" ]] && DOCTOR_KEYS=(--keys "$OUT/keys.txt")  # else the doctor checks the whole split
[[ -n "$KEYS" ]] || KEYS=$(cd "$WORK" && "$PY" -c "import json, os; s = json.load(open('dataset/split/split.json')); print(' '.join(k for k in s['dev']['all'] + s['test']['all'] if os.path.isdir('data/repos_clean/' + k)))")
[[ -f "$OUT/keys.txt" ]] && ! diff -q <(echo "$KEYS" | tr ' ' '\n') "$OUT/keys.txt" >/dev/null && {
  echo "keys differ from this run's keys.txt: refusing"; exit 1; }
echo "$KEYS" | tr ' ' '\n' > "$OUT/keys.txt"
# SAMPLE=dataset/split/sample.json runs only the paper's stratified sample (evaluation/sample.py), a subset of keys.txt
SAMPLE=${SAMPLE:-}
if [[ -n "$SAMPLE" ]]; then
  KEYS=$(cd "$WORK" && "$PY" -c "import json, sys; print(' '.join(json.load(open(sys.argv[1]))['sample']))" "$SAMPLE")
  extra=$(comm -23 <(echo "$KEYS" | tr ' ' '\n' | sort) <(sort "$OUT/keys.txt"))
  [[ -n "$extra" ]] && { echo "the sample has keys outside this run's keys.txt: refusing: $extra"; exit 1; }
  cp "$(cd "$WORK" && realpath "$SAMPLE")" "$OUT/env/$SESSION/sample.json" || { echo "cannot copy $SAMPLE"; exit 1; }
  DOCTOR_KEYS=(--keys "$OUT/env/$SESSION/keys.txt")
fi
echo "$KEYS" | tr ' ' '\n' > "$OUT/env/$SESSION/keys.txt"   # the repositories this session runs
metric() { curl -s "$SERVER/metrics" | awk -v n="$1" '$1 ~ "^"n"(_total)?({|$)" {s+=$2} END {printf "%d", s}'; }
gauge() { curl -s "$SERVER/metrics" | awk -v n="$1" '$1 ~ "^"n"({|$)" {s+=$2} END {printf "%g", s}'; }
part() {  # part <tag> <name> <command...>: runs one part, its model calls logged in full; records exit and wall time
  local tag=$1 name=$2; shift 2
  local t0 rc start; t0=$(date +%s); start=$(date +%FT%T%z)
  mkdir -p "$OUT/$tag/$name"
  (cd "$WORK" && ARCHVIEW_CALL_LOG="$OUT/$tag/$name/calls.jsonl" "$@") >> "$OUT/$tag.$name.log" 2>&1
  rc=$?
  echo "{\"tag\": \"$tag\", \"part\": \"$name\", \"exit\": $rc, \"start\": \"$start\", \"end\": \"$(date +%FT%T%z)\", \"wall_s\": $(( $(date +%s) - t0 ))}" | tee -a "$OUT/summary.jsonl"
}
monitor() {  # monitor <tag>: server load every 15 s, until killed
  local tag=$1
  [[ -f "$OUT/$tag.load.tsv" ]] || echo -e "time\trunning\twaiting\tkv_cache_usage\tgen_tokens\tprompt_tokens\tpreemptions" > "$OUT/$tag.load.tsv"
  while true; do
    echo -e "$(date +%FT%T)\t$(gauge vllm:num_requests_running)\t$(gauge vllm:num_requests_waiting)\t$(gauge vllm:kv_cache_usage_perc)\t$(metric vllm:generation_tokens)\t$(metric vllm:prompt_tokens)\t$(metric vllm:num_preemptions)" >> "$OUT/$tag.load.tsv"
    sleep 15
  done
}

for model in $MODELS; do
  tag=$(basename "$model" | tr 'A-Z.' 'a-z-')-bf16-nothink
  inflight=${MAX_INFLIGHT:-$(inflight_for "$model")}
  repo_workers=${REPO_WORKERS:-$(( inflight / 2 ))}   # enough repositories open to keep $inflight requests queued
  baseline_workers=${BASELINE_WORKERS:-$inflight}
  echo "=== $model ($tag) $(date '+%F %T')"
  if ! MODEL="$model" THINKING=off MAX_NUM_SEQS=$inflight "$HERE/serve_vllm.sh" >> "$OUT/$tag.serve.log" 2>&1; then
    echo "$tag: server failed to start"; tail -5 "$OUT/$tag.serve.log"; continue
  fi
  if ! (cd "$WORK" && "$PY" -m viewsmith.doctor --server "$SERVER" "${DOCTOR_KEYS[@]}") >> "$OUT/$tag.doctor.log" 2>&1; then
    echo "$tag: environment check failed, nothing run:"; grep FAIL "$OUT/$tag.doctor.log"; "$HERE/serve_vllm.sh" stop; exit 1
  fi
  docker logs -f archview-vllm >> "$OUT/$tag.vllm.log" 2>&1 &   # streamed, so a crash cannot lose it
  vlog=$!
  monitor "$tag" & mon=$!
  nvidia-smi --query-gpu=timestamp,utilization.gpu,utilization.memory,power.draw,temperature.gpu,clocks.sm \
      --format=csv -l 15 >> "$OUT/$tag.gpu.csv" 2>&1 &   # GPU use every 15 s
  smi=$!
  curl -s "$SERVER/metrics" > "$OUT/$tag.metrics.start.$SESSION.prom"
  g0=$(metric vllm:generation_tokens); p0=$(metric vllm:prompt_tokens); t0=$(date +%s)
  [[ " $PARTS " == *" slm "* ]] && part "$tag" slm "$PY" -m viewsmith.batch data/repos_clean data/specs "$OUT/$tag/slm/prepared" "$OUT/$tag/slm/c" \
      "$OUT/$tag/slm/out" $KEYS --i-mean-test --server "$SERVER" --model-tag "$tag" --seed "$SEED" \
      --repo-workers "$repo_workers" --chunk-workers "$CHUNK_WORKERS" --max-inflight "$inflight"
  [[ " $PARTS " == *" baseline "* ]] && part "$tag" baseline "$PY" -m baselines.archview_step0 data/repos_clean data/specs "$OUT/$tag/baseline" $KEYS \
      --i-mean-test --server "$SERVER" --model-tag "$tag" --seed "$SEED" \
      --workers "$baseline_workers" --max-inflight "$inflight" ${ALLOW_CHANGE:+--allow-change}
  curl -s "$SERVER/metrics" > "$OUT/$tag.metrics.end.$SESSION.prom"
  echo "{\"tag\": \"$tag\", \"part\": \"model\", \"wall_s\": $(( $(date +%s) - t0 )), \"gen_tokens\": $(( $(metric vllm:generation_tokens) - g0 )), \"prompt_tokens\": $(( $(metric vllm:prompt_tokens) - p0 ))}" | tee -a "$OUT/summary.jsonl"
  # the latest record per repository (a resume appends): errors, images drawn, repositories done
  "$PY" - "$tag" "$OUT/$tag/slm/out/batch_log.jsonl" "$OUT/$tag/baseline/step0_log.jsonl" <<'PYEOF'
import json, os, sys
def last(p):
    recs = {}
    for line in (open(p, encoding='utf-8') if os.path.exists(p) else []):
        try:
            r = json.loads(line); recs[r['key']] = r
        except (ValueError, KeyError):
            pass
    return recs
s, b = last(sys.argv[2]), last(sys.argv[3])
print(f"{sys.argv[1]}: slm {len(s)} repos, {sum('error' in r for r in s.values())} errors; baseline {len(b)} repos, "
      f"{sum('error' in r for r in b.values())} errors, {sum(bool(r.get('success')) for r in b.values())} drawn")
PYEOF
  kill "$mon" "$smi" 2>/dev/null
  "$HERE/serve_vllm.sh" stop   # ends the streamed log too
  wait "$vlog" 2>/dev/null
  for f in "$OUT/$tag/slm/calls.jsonl" "$OUT/$tag/baseline/calls.jsonl"; do   # appended: a resume keeps both sessions
    [[ -f "$f" ]] && gzip -c "$f" >> "$f.gz" && mv "$f" "$f.$SESSION.done"
  done
done
echo "run finished $(date '+%F %T %z'); results in $OUT"
