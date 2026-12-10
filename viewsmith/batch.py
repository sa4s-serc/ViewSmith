"""Whole-dataset driver for a GPU server: prepare + generate for many repositories at once, one model server.

Each repository goes through prepare (file selection, fact extraction, config facts, cleaning) and then the view
pipeline (run.run: steps A-G). Repositories are processed concurrently so the server always has a full batch:

  --repo-workers R    repositories in flight (each runs prepare then run, start to finish)
  --chunk-workers W   fact-extraction calls in flight per repository
  --max-inflight M    cap on open HTTP requests over the whole process; serving/run_experiment.sh sets it to the
                      server's --max-num-seqs (vLLM). The baseline runs at the same time with the same cap, so the
                      server holds a queue of up to one batch more, which keeps the GPU busy

Repositories start largest first (bytes of text), so the longest jobs do not trail at the end of the run when the
batch has thinned out. Everything is resumable: a repository with <prepared>/<key>/clean.json skips prepare, one
with <out>/<key>/view.png is skipped entirely (--force redoes both). One JSON line per repository goes to stdout
and to <out>/batch_log.jsonl.

The method is unchanged: the same prepare() and run() as the one-at-a-time drivers, with the same seeds; only the
order and overlap of the calls change.

Usage:
  python -m viewsmith.batch <repos_dir> <specs_dir> <prepared_dir> <c_dir> <out_dir> \\
      --server http://127.0.0.1:8000 --model-tag qwen35-4b-vllm \\
      [--split dev|test|all] [--repo-workers 48] [--chunk-workers 16] [--max-inflight 256] [key ...]
"""
import argparse
import json
import os
import sys
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed

from viewsmith import llm, manifest
from viewsmith.guard import refuse_test
from viewsmith.indexing.run import check_reuse, prepare
from viewsmith.rendering import check_tools
from viewsmith.run import run
from viewsmith.design.component_designer import SEED

HERE = os.path.dirname(os.path.abspath(__file__))
SPLIT = os.path.join(HERE, '..', 'dataset', 'split', 'split.json')
SKIP = {'.git', 'node_modules', '.venv', 'venv', '__pycache__'}


def repo_bytes(path):
    total = 0
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for f in files:
            try:
                total += os.path.getsize(os.path.join(root, f))
            except OSError:
                pass
    return total


def one(a, key, log_lock):
    rec = {'key': key}
    t0 = time.time()
    repo = os.path.join(a.repos, key)
    try:
        if not a.force and os.path.exists(os.path.join(a.prepared, key, 'clean.json')):
            check_reuse(a.prepared, key, a.model_tag, a.server)
        else:
            spec = json.load(open(os.path.join(a.specs, f'{key}.json'), encoding='utf-8'))
            rec['prepare'] = prepare(repo, spec, a.prepared, a.server, a.budget, a.model_tag, a.chunk_workers)
        rec['view'] = run(repo, a.prepared, a.c_dir, a.out, key, a.server, seed=a.seed, model_tag=a.model_tag,
                          force=a.force)
    except Exception as e:  # one repository failing never stops the batch
        rec['error'] = f'{type(e).__name__}: {e}'[:500]
        rec['trace'] = traceback.format_exc()[-2000:]
    rec['wall_seconds'] = round(time.time() - t0, 1)
    with log_lock:
        with open(os.path.join(a.out, 'batch_log.jsonl'), 'a', encoding='utf-8') as f:
            f.write(json.dumps(rec, ensure_ascii=False) + '\n')
    return rec


def main():
    ap = argparse.ArgumentParser()
    for name in ('repos', 'specs', 'prepared', 'c_dir', 'out'):
        ap.add_argument(name)
    ap.add_argument('keys', nargs='*')
    ap.add_argument('--split', choices=['dev', 'test', 'all'], default=None,
                    help='take the keys from dataset/split/split.json (the test split needs --i-mean-test)')
    ap.add_argument('--i-mean-test', action='store_true', help='guard: the test split is run once, when approved')
    ap.add_argument('--server', default='http://127.0.0.1:8000')
    ap.add_argument('--model-tag', required=True, help='cache namespace, e.g. qwen35-4b-bf16-vllm')
    ap.add_argument('--seed', type=int, default=SEED)
    ap.add_argument('--budget', type=int, default=400)
    ap.add_argument('--repo-workers', type=int, default=48)
    ap.add_argument('--chunk-workers', type=int, default=16)
    ap.add_argument('--max-inflight', type=int, default=256)
    ap.add_argument('--force', action='store_true')
    ap.add_argument('--allow-change', action='store_true', help='resume with other code or call identity')
    a = ap.parse_args()
    check_tools()

    keys = list(a.keys)
    if a.split:
        if a.split in ('test', 'all') and not a.i_mean_test:
            sys.exit('refusing to run the test split without --i-mean-test (protocol: test is run once, approved)')
        sp = json.load(open(SPLIT, encoding='utf-8'))
        keys += sp['dev']['all'] if a.split == 'dev' else sp['test']['all'] if a.split == 'test' else \
            sp['dev']['all'] + sp['test']['all']
    if not keys:
        keys = sorted(os.path.splitext(f)[0] for f in os.listdir(a.specs) if f.endswith('.json'))
    keys = [k for k in dict.fromkeys(keys)
            if os.path.isdir(os.path.join(a.repos, k)) and os.path.isfile(os.path.join(a.specs, f'{k}.json'))]
    refuse_test(keys, a.i_mean_test)
    todo = [k for k in keys if a.force or not os.path.exists(os.path.join(a.out, k, 'view.png'))]
    todo.sort(key=lambda k: -repo_bytes(os.path.join(a.repos, k)))  # longest first

    os.makedirs(a.out, exist_ok=True)
    manifest.write(a.out, 'viewsmith.batch', a, a.server, a.allow_change)
    llm.set_max_inflight(a.max_inflight)
    info = llm.server_info(a.server)
    print(json.dumps({'start': time.strftime('%Y-%m-%d %H:%M:%S'), 'server': a.server, **info,
                      'repos': len(todo), 'skipped_done': len(keys) - len(todo), 'repo_workers': a.repo_workers,
                      'chunk_workers': a.chunk_workers, 'max_inflight': a.max_inflight}), flush=True)
    t0, done, failed = time.time(), 0, 0
    lock = threading.Lock()
    with ThreadPoolExecutor(max_workers=a.repo_workers) as pool:
        futs = [pool.submit(one, a, k, lock) for k in todo]
        for fut in as_completed(futs):
            rec = fut.result()
            done += 1
            failed += 'error' in rec
            brief = {k: v for k, v in rec.items() if k != 'trace'}
            brief['progress'] = f'{done}/{len(todo)} ({failed} failed, {round((time.time() - t0) / 60, 1)} min)'
            print(json.dumps(brief, ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
