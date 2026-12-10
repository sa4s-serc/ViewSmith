"""Throughput vs concurrency for the pipeline's real workload, against a running vLLM (or llama.cpp) server.

The workload is the fact-extraction requests themselves (about 90% of the pipeline's tokens): the same system
prompt, JSON schema, chunking and sanitising as prepare/fact_extractor.py, built from the development repositories
(never the test split). Requests go through viewsmith.llm, so they carry exactly the fields a real run sends.

For each concurrency level C, C workers keep C requests open for --warmup + --window seconds. Throughput is read
from vLLM's Prometheus counters (/metrics: generation and prompt tokens, preemptions, spec-decode acceptance)
over the window only, so requests that straddle the window edges are counted correctly. Latency percentiles are
over the requests that finished inside the window. Each level draws fresh requests (a request reused later gets a
unique tag so the prefix cache cannot skip its prefill).

Usage:
  python serving/bench_concurrency.py <repos_dir> --server http://127.0.0.1:8000 --label bf16 \\
      --levels 1,8,16,32,64,128,192,256,384 --window 90 --out serving/results/bench.csv [--keys k1 k2 ...]
"""
import argparse
import csv
import json
import os
import random
import re
import sys
import threading
import time
import urllib.request

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from viewsmith import llm  # noqa: E402
from viewsmith.indexing import file_selector  # noqa: E402
from viewsmith.indexing.fact_extractor import SCHEMA, SYSTEM, chunks  # noqa: E402
from viewsmith.sanitize import sanitize_text  # noqa: E402

SPLIT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'dataset', 'split', 'split.json')
METRICS = {  # vLLM v1 metric names (with and without the _total suffix that some versions add)
    'gen': 'vllm:generation_tokens', 'prompt': 'vllm:prompt_tokens', 'preempt': 'vllm:num_preemptions',
    'draft': 'vllm:spec_decode_num_draft_tokens', 'accepted': 'vllm:spec_decode_num_accepted_tokens',
    'prefix_hit': 'vllm:prefix_cache_hits', 'prefix_q': 'vllm:prefix_cache_queries',
}


def workload(repos, keys, budget, seed):
    reqs = []
    for k in keys:
        root = os.path.join(repos, k)
        if not os.path.isdir(root):
            continue
        for s in file_selector.select(root, budget)['selected']:
            try:
                raw = open(os.path.join(root, s['file']), encoding='utf-8', errors='ignore').read()
            except OSError:
                continue
            text, _ = sanitize_text(s['file'], raw)
            for _, body in chunks(text):
                reqs.append((s['file'], body))
    random.Random(seed).shuffle(reqs)
    return reqs


def scrape(server):
    try:
        with urllib.request.urlopen(server.rstrip('/') + '/metrics', timeout=10) as r:
            text = r.read().decode()
    except OSError:
        return {}
    out = {}
    for key, name in METRICS.items():
        vals = re.findall(rf'^{re.escape(name)}(?:_total)?(?:{{[^}}]*}})?\s+([0-9.eE+-]+)$', text, re.M)
        if vals:
            out[key] = sum(float(v) for v in vals)
    return out


def level(server, pool, cursor, c, warmup, window):
    lat, done_tok, errors, bad_json, finishes = [], [], 0, 0, {}
    lock = threading.Lock()
    t_start = time.time()
    t_win0, t_win1 = t_start + warmup, t_start + warmup + window

    def worker():
        nonlocal errors, bad_json
        while time.time() < t_win1:
            with lock:
                i = cursor[0]
                cursor[0] += 1
            path, body = pool[i % len(pool)]
            if i >= len(pool):  # reused request: unique tag so its prefill is not served from the prefix cache
                body = f'[bench {i}]\n{body}'
            msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': f'File: {path}\n\n{body}'}]
            t0 = time.time()
            try:
                out, fin, u, _ = llm.ask_with_usage(server, msgs, 1600, 0, None, SCHEMA, schema_name='facts')
                if fin != 'length':
                    try:  # structured output must still hold (MTP + grammar has been reported to break it)
                        obj = json.loads(out)
                        assert isinstance(obj.get('elements'), list) and isinstance(obj.get('relations'), list)
                    except Exception:
                        with lock:
                            bad_json += 1
            except Exception:
                with lock:
                    errors += 1
                continue
            t1 = time.time()
            with lock:
                finishes[fin] = finishes.get(fin, 0) + 1
                if t0 >= t_win0 and t1 <= t_win1:
                    lat.append(t1 - t0)
                    done_tok.append(u['completion_tokens'])

    threads = [threading.Thread(target=worker, daemon=True) for _ in range(c)]
    for t in threads:
        t.start()
    time.sleep(max(0.0, t_win0 - time.time()))
    m0, w0 = scrape(server), time.time()
    time.sleep(max(0.0, t_win1 - time.time()))
    m1, w1 = scrape(server), time.time()
    for t in threads:  # drain: in-flight requests finish before the next level starts
        t.join()
    span = w1 - w0
    d = {k: m1.get(k, 0) - m0.get(k, 0) for k in m1}
    lat.sort()
    pct = lambda p: round(lat[min(len(lat) - 1, int(p * len(lat)))], 2) if lat else None
    row = {
        'concurrency': c,
        'gen_tok_s': round(d['gen'] / span, 1) if 'gen' in d else round(sum(done_tok) / span, 1),
        'prompt_tok_s': round(d.get('prompt', 0) / span, 1),
        'req_s': round(len(lat) / span, 2),
        'lat_p50_s': pct(0.5), 'lat_p95_s': pct(0.95),
        'per_stream_tok_s': round(sum(done_tok) / sum(lat), 1) if lat else None,
        'preemptions': int(d.get('preempt', 0)),
        'spec_accept_rate': round(d['accepted'] / d['draft'], 3) if d.get('draft') else None,
        'prefix_hit_rate': round(d['prefix_hit'] / d['prefix_q'], 3) if d.get('prefix_q') else None,
        'errors': errors, 'bad_json': bad_json, 'length_cut': finishes.get('length', 0),
        'source': 'metrics' if 'gen' in d else 'client',
    }
    return row


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repos')
    ap.add_argument('--server', default='http://127.0.0.1:8000')
    ap.add_argument('--label', required=True, help='server configuration name, e.g. bf16, bf16-mtp2, fp8')
    ap.add_argument('--levels', default='1,8,16,32,64,128,192,256,384')
    ap.add_argument('--warmup', type=float, default=20)
    ap.add_argument('--window', type=float, default=90)
    ap.add_argument('--budget', type=int, default=400)
    ap.add_argument('--seed', type=int, default=7)
    ap.add_argument('--keys', nargs='*', help='repositories to draw requests from (default: the dev split)')
    ap.add_argument('--out', default='serving/results/bench.csv')
    a = ap.parse_args()

    keys = a.keys or json.load(open(SPLIT))['dev']['all']
    pool = workload(a.repos, keys, a.budget, a.seed)
    if not pool:
        sys.exit(f'no requests built from {a.repos} for {len(keys)} keys')
    info = llm.server_info(a.server)
    print(json.dumps({'label': a.label, **info, 'pool_requests': len(pool)}), flush=True)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    new = not os.path.exists(a.out)
    cursor = [0]
    with open(a.out, 'a', newline='') as f:
        w = None
        for c in [int(x) for x in a.levels.split(',')]:
            row = {'label': a.label, 'model': info.get('model'), **level(a.server, pool, cursor, c, a.warmup, a.window)}
            print(json.dumps(row), flush=True)
            if w is None:
                w = csv.DictWriter(f, fieldnames=list(row))
                if new:
                    w.writeheader()
            w.writerow(row)
            f.flush()


if __name__ == '__main__':
    main()
