"""How much does the serving setup change the pipeline's outputs? Compares two runs of the same repositories.

Typical use: the judged v1.1 development run (laptop, llama.cpp, Qwen3.5-4B Q4_K_M) against the same development
repositories run on the GPU server (vLLM, BF16 or FP8). Per repository it reports
  - fact inventory: Jaccard of the cleaned element keys (prepare step),
  - step C: Jaccard of the voted component names (normalised), and the component counts,
  - final view: element and arrow counts.
Exact equality is not expected (different precision and kernels); the point is to know the size of the shift
before mixing numbers from the two setups in one table. If the shift is large, re-run the development set (and
every baseline that shares the model) on the server so all compared numbers come from one setup.

Usage:
  python serving/parity_check.py --a-prepared A/prepared --a-c A/c --a-out A/out \\
                                 --b-prepared B/prepared --b-c B/c --b-out B/out [key ...]
Any of the three pairs may be omitted.
"""
import argparse
import json
import os
import re
import statistics as st


def load(p):
    try:
        return json.load(open(p, encoding='utf-8'))
    except (OSError, ValueError):
        return None


def jac(a, b):
    return round(len(a & b) / len(a | b), 3) if a or b else 1.0


def norm(n):
    return re.sub(r'[^a-z0-9]', '', n.lower())


def main():
    ap = argparse.ArgumentParser()
    for side in 'ab':
        for what in ('prepared', 'c', 'out'):
            ap.add_argument(f'--{side}-{what}')
    ap.add_argument('keys', nargs='*')
    a = ap.parse_args()
    keys = a.keys or sorted(set(os.listdir(a.a_c or a.a_prepared or a.a_out)) & set(os.listdir(a.b_c or a.b_prepared or a.b_out)))
    keys = sorted({os.path.splitext(k)[0] for k in keys})
    rows = []
    for k in keys:
        r = {'key': k}
        if a.a_prepared and a.b_prepared:
            ia, ib = load(f'{a.a_prepared}/{k}/clean.json'), load(f'{a.b_prepared}/{k}/clean.json')
            if ia and ib:
                ka, kb = {e.get('key') or norm(e['names'][0]) for e in ia['elements']}, \
                         {e.get('key') or norm(e['names'][0]) for e in ib['elements']}
                r.update(facts_a=len(ka), facts_b=len(kb), facts_jaccard=jac(ka, kb))
        if a.a_c and a.b_c:
            ca, cb = load(f'{a.a_c}/{k}.json'), load(f'{a.b_c}/{k}.json')
            if ca and cb:
                na, nb = {norm(c['name']) for c in ca['components']}, {norm(c['name']) for c in cb['components']}
                r.update(comps_a=len(na), comps_b=len(nb), comps_jaccard=jac(na, nb))
        if a.a_out and a.b_out:
            va, vb = load(f'{a.a_out}/{k}/view.json'), load(f'{a.b_out}/{k}/view.json')
            if va and vb:
                r.update(elements_a=len(va['elements']), elements_b=len(vb['elements']),
                         arrows_a=len(va['relations']), arrows_b=len(vb['relations']))
        if len(r) > 1:
            rows.append(r)
            print(json.dumps(r))
    summary = {'repos': len(rows)}
    for f in ('facts_jaccard', 'comps_jaccard'):
        v = [r[f] for r in rows if f in r]
        if v:
            summary[f + '_median'] = round(st.median(v), 3)
            summary[f + '_mean'] = round(st.mean(v), 3)
    for f in ('comps', 'elements', 'arrows'):
        da = [r[f + '_b'] - r[f + '_a'] for r in rows if f + '_a' in r]
        if da:
            summary[f + '_mean_diff_b_minus_a'] = round(st.mean(da), 2)
    print(json.dumps({'summary': summary}))


if __name__ == '__main__':
    main()
