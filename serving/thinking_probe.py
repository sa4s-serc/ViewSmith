"""How long does thinking run on one real fact-extraction request, at the pipeline's temperature 0 versus the
model card's thinking-mode sampling? Sends N copies of each concurrently (different seeds) and prints reasoning
tokens, finish reasons and whether the JSON answer parses.

Usage: python serving/thinking_probe.py --server http://127.0.0.1:8000 [--n 4]
"""
import argparse
import json
import os
import sys
import time
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from viewsmith import llm  # noqa: E402
from viewsmith.indexing.fact_extractor import SCHEMA, SYSTEM  # noqa: E402
from serving.smoke_test import CODE  # noqa: E402

SETTINGS = {
    'pipeline (temp 0, llama.cpp sampler)': {'temperature': 0},
    'card (temp 1.0, top_p 0.95, top_k 20)': {'temperature': 1.0, 'top_p': 0.95, 'top_k': 20, 'min_p': 0},
}


def one(server, setting, seed):
    msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': f'File: app.py\n\n{CODE}'}]
    body = llm.build_request(server, msgs, 1600, 0, seed, SCHEMA, 'facts')
    body.update(setting)  # overrides the client's own sampling, to compare the two settings
    t0 = time.time()
    out = llm._post(server, json.dumps(body).encode())
    c = out['choices'][0]
    try:
        ok = isinstance(json.loads(c['message'].get('content') or '')['elements'], list)
    except Exception:
        ok = False
    return out['usage']['completion_tokens'], c['finish_reason'], ok, round(time.time() - t0)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--server', default='http://127.0.0.1:8000')
    ap.add_argument('--n', type=int, default=4)
    a = ap.parse_args()
    print(json.dumps(llm.server_info(a.server)), flush=True)
    for name, setting in SETTINGS.items():
        with ThreadPoolExecutor(a.n) as pool:
            res = list(pool.map(lambda k: one(a.server, setting, 1000 + k), range(a.n)))
        print(json.dumps({'setting': name, 'completion_tokens': [r[0] for r in res], 'finish': [r[1] for r in res],
                          'json_ok': [r[2] for r in res], 'seconds': [r[3] for r in res]}), flush=True)


if __name__ == '__main__':
    main()
