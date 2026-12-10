"""Why do some fact-extraction answers not parse? Sends the same extraction requests at several concurrency levels
and saves every response whole (answer, reasoning, finish reason, token counts), so the failure rate per level is a
rate, not a count, and the failed answers can be read.

Usage: python serving/json_probe.py <repos_dir> --server http://127.0.0.1:8000 --levels 8,128 --n 128 \
           --out serving/results/json_probe_k2.jsonl [--keys k1 k2 ...]
"""
import argparse
import json
import os
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from viewsmith import llm  # noqa: E402
from viewsmith.indexing.fact_extractor import SCHEMA, SYSTEM  # noqa: E402
from serving.bench_concurrency import workload  # noqa: E402


def one(server, path, body, tag):
    msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': f'File: {path}\n\n{body}'}]
    req = llm.build_request(server, msgs, 1600, 0, None, SCHEMA, 'facts')
    r = urllib.request.Request(server.rstrip('/') + '/v1/chat/completions', data=json.dumps(req).encode(),
                               headers={'Content-Type': 'application/json'})
    t0 = time.time()
    with urllib.request.urlopen(r, timeout=3600) as resp:
        out = json.load(resp)
    c = out['choices'][0]
    m = c['message']
    content = m.get('content') or ''
    reasoning = m.get('reasoning_content') or m.get('reasoning') or ''
    try:
        json.loads(content)
        ok = True
    except ValueError:
        ok = False
    return {'level': tag, 'file': path, 'ok': ok, 'finish': c.get('finish_reason'), 'seconds': round(time.time() - t0, 1),
            'completion_tokens': out.get('usage', {}).get('completion_tokens'), 'content_chars': len(content),
            'reasoning_chars': len(reasoning), 'content': content if not ok else content[:200],
            'reasoning_head': reasoning[:400], 'reasoning_tail': reasoning[-400:]}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('repos')
    ap.add_argument('--server', default='http://127.0.0.1:8000')
    ap.add_argument('--levels', default='8,128')
    ap.add_argument('--n', type=int, default=128)
    ap.add_argument('--keys', nargs='*', default=['OpenPSD_modelbank', 'oracle-quickstart_oci-jenkins',
                                                  'ShiftLeftSecurity_traceleft', 'blentle_hikarikeeper'])
    ap.add_argument('--out', required=True)
    a = ap.parse_args()
    reqs = workload(a.repos, a.keys, 400, 7)[:a.n]
    print(json.dumps({'model': llm.server_info(a.server)['model'], 'requests': len(reqs),
                      'chat_template_kwargs': llm.thinking_kwargs(llm.server_info(a.server)['model'])}), flush=True)
    lock = threading.Lock()
    with open(a.out, 'a') as f:
        for c in [int(x) for x in a.levels.split(',')]:
            rows = []
            with ThreadPoolExecutor(c) as ex:
                for row in ex.map(lambda pb: one(a.server, pb[0], pb[1], c), reqs):
                    rows.append(row)
                    with lock:
                        f.write(json.dumps(row) + '\n')
            bad = [r for r in rows if not r['ok']]
            print(json.dumps({'concurrency': c, 'requests': len(rows), 'bad': len(bad),
                              'bad_rate': round(len(bad) / len(rows), 3),
                              'bad_finish': {k: sum(r['finish'] == k for r in bad) for k in {r['finish'] for r in bad}},
                              'bad_empty_content': sum(r['content_chars'] == 0 for r in bad)}), flush=True)


if __name__ == '__main__':
    main()
