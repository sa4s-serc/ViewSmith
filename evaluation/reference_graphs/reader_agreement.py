"""Agreement between two independent readers of the same reference image (no model, deterministic).

Components are matched one to one by label similarity (optimal assignment, pairs below THRESHOLD unmatched; the
procedure of Dijkman et al. 2011 with their 0.5 threshold). Then, under that matching:
  node F1   matched components over both readers' component counts
  edge F1   directed edges present in both graphs (a bidirectional edge counts as two directed edges)
  group F1  for matched component pairs, whether they share an innermost group in both graphs (pairwise co-membership)
Label similarity: normalised character-level ratio (difflib) of lower-cased labels with punctuation removed, and a
token-overlap score; the larger of the two is used. This only measures how reliably the references can be read; it is
not the scoring metric.

Usage: python reader_agreement.py <ref_graphs_dir>   (writes <dir>/reader_agreement.json and prints a table)
"""
import difflib
import itertools
import json
import os
import re
import sys

from scipy.optimize import linear_sum_assignment

THRESHOLD = 0.5


def norm(s):
    return re.sub(r'[^\w ]', '', s.lower().replace('_', ' ')).strip()  # unicode-aware: keeps CJK and other scripts


def sim(a, b):
    a, b = norm(a), norm(b)
    if not a or not b:
        return 0.0
    r = difflib.SequenceMatcher(None, a, b).ratio()
    ta, tb = set(a.split()), set(b.split())
    t = len(ta & tb) / len(ta | tb) if ta | tb else 0.0
    sub = 1.0 if (a in b or b in a) and min(len(a), len(b)) >= 4 else 0.0
    return max(r, t, 0.9 * sub)


def f1(tp, a, b):
    if a == 0 and b == 0:
        return None
    p, r = (tp / a if a else 0.0), (tp / b if b else 0.0)
    return 2 * p * r / (p + r) if p + r else 0.0


def items(g):
    """Nodes and groups as one list of (id, label, is_group)."""
    return [(n['id'], n['label'], False) for n in g['nodes']] + [(x['id'], x['label'], True) for x in g['groups']]


def match(A, B):
    """One-to-one matching between two item lists of the same kind; returns {a_id: b_id}."""
    if not A or not B:
        return {}
    m = [[sim(a[1], b[1]) for b in B] for a in A]
    rows, cols = linear_sum_assignment([[-v for v in r] for r in m])
    return {A[i][0]: B[j][0] for i, j in zip(rows, cols) if m[i][j] >= THRESHOLD}


def edges(g, mp=None):
    out = set()
    for e in g['edges']:
        a, b = e['from'], e['to']
        if mp is not None:
            a, b = mp.get(a), mp.get(b)
            if a is None or b is None:
                continue
        out.add((a, b))
        if e['direction'] == 'both':
            out.add((b, a))
        elif e['direction'] == 'none':
            out.add((b, a))
    return out


def compare(g1, g2):
    n1 = [i for i in items(g1) if not i[2]]; n2 = [i for i in items(g2) if not i[2]]
    gr1 = [i for i in items(g1) if i[2]]; gr2 = [i for i in items(g2) if i[2]]
    mn = match(n1, n2); mg = match(gr1, gr2)
    mp = {**mn, **mg}
    e1 = edges(g1); e2 = edges(g2)
    inv = {v: k for k, v in mp.items()}
    tp = {(a, b) for (a, b) in e1 if (mp.get(a), mp.get(b)) in e2}
    # co-membership of matched components
    grp1 = {n['id']: n.get('group') for n in g1['nodes']}; grp2 = {n['id']: n.get('group') for n in g2['nodes']}
    ids = sorted(mn)
    agree = tot = 0
    for a, b in itertools.combinations(ids, 2):
        s1 = grp1[a] is not None and grp1[a] == grp1[b]
        s2 = grp2[mn[a]] is not None and grp2[mn[a]] == grp2[mn[b]]
        if s1 or s2:
            tot += 1; agree += (s1 and s2)
    return {'nodes': [len(n1), len(n2), len(mn)], 'groups': [len(gr1), len(gr2), len(mg)],
            'edges': [len(e1), len(e2), len(tp)],
            'node_f1': f1(len(mn), len(n1), len(n2)), 'group_f1': f1(len(mg), len(gr1), len(gr2)),
            'edge_f1': f1(len(tp), len(e1), len(e2)), 'comembership_agreement': (agree / tot if tot else None)}


if __name__ == '__main__':
    D = sys.argv[1]
    res = {}
    for f in sorted(os.listdir(f'{D}/readerA')):
        if f.endswith('.json') and os.path.exists(f'{D}/readerB/{f}'):
            res[f[:-5]] = compare(json.load(open(f'{D}/readerA/{f}')), json.load(open(f'{D}/readerB/{f}')))
    json.dump(res, open(f'{D}/reader_agreement.json', 'w'), indent=1)
    fmt = lambda v: '  -  ' if v is None else f'{v:.2f}'
    print(f'{"repo":58s} nodes(A,B,match)  edges(A,B,match)  nodeF1 edgeF1 groupF1 co-mem')
    for k, r in sorted(res.items(), key=lambda kv: (kv[1]['edge_f1'] if kv[1]['edge_f1'] is not None else 2)):
        print(f'{k[:58]:58s} {str(r["nodes"]):16s} {str(r["edges"]):16s} {fmt(r["node_f1"])}   {fmt(r["edge_f1"])}   {fmt(r["group_f1"])}    {fmt(r["comembership_agreement"])}')
    for key in ('node_f1', 'edge_f1', 'group_f1', 'comembership_agreement'):
        v = [r[key] for r in res.values() if r[key] is not None]
        print(f'mean {key}: {sum(v) / len(v):.3f} over {len(v)} images' if v else f'{key}: no data')
