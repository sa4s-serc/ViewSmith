"""Structural evaluation of the sample (R2ABench's L1, l1.py): alignment cases, then scores.

build  For every repository of the sample and every system: the reference graph (a reference_graphs JSON, graphs.
       from_reference) and the graph of what the system drew (drawn.py). A view is valid (R2ABench's L0) when the system
       drew an image and its drawing code can be read; otherwise it is recorded as failed, with the reason. Every valid
       view becomes a blind case for an aligner (ALIGN_PROMPT.md): components only, as anonymous ids r1.. and p1..,
       with the spec's view context; cases are shuffled; the key, the graphs and the failures go to <OUT>_key/, outside
       the folder the aligners read.
score  Reads the aligners' answers (<OUT>/answers/caseNNNN.json), checks them (l1.validate_alignment; an invalid
       answer stops the scoring: re-align it), and computes the L1 metrics. Main table: every view, a failed view
       scoring 0 on every metric (the judge's rule, the same for every system). Secondary: valid views only (R2ABench's
       convention), on the repositories where both systems of a pair drew. Per pre-registered pair and metric: mean
       difference, Wilcoxon signed-rank (Pratt zeros, sign-flip permutation p), rank-biserial, Holm over the pairs.
       A metric that is undefined for a valid view (e.g. edge F1 with no edges on either side) leaves that repository
       out of that metric's test, and the n is reported.

Systems: NAME=slm:<dir>       ViewSmith outputs (<dir>/<key>/view.png and view.py or view.puml)
         NAME=baseline:<dir>  baseline outputs (<dir>/<key>/step0_meta.json; the drawing code is attempt_<attempts_used>.py)
         NAME=released:<dir>  ArchView's released outputs (<dir>/images/<key>.png and its drawing code <dir>/scripts/<key>.py)

Usage: python -m evaluation.graph_metrics.structural build OUT --refs DIR --system NAME=KIND:DIR [...] [--sample ...]
       python -m evaluation.graph_metrics.structural build OUT --add --refs DIR --system NAME=KIND:DIR   (later systems)
       python -m evaluation.graph_metrics.structural build OUT --refresh --refs DIR --system NAME=KIND:DIR
              (a system already in the run whose failed runs were redone: only its repositories recorded as
               'no step0_meta.json' are read again, and become cases or failures with the new reason)
       python -m evaluation.graph_metrics.structural score OUT --pair A,B [--pair ...] [--resamples N]
"""
import argparse
import json
import os
import random
import shutil
import sys

import numpy as np
from scipy.stats import PermutationMethod, wilcoxon

from ..judge.score import holm, rank_biserial
from .drawn import DrawnError, parse
from .graphs import Graph, from_reference
from .l1 import evaluate, normalize_alignment

HERE = os.path.dirname(os.path.abspath(__file__))
GIVEN = ['Repository Name', 'Concern', 'Behavior', 'Granularity', 'Components Nature', 'Connectors Nature',
         'Architecture Scope', 'Architectural Styles', 'Nested Components?']  # spec fields the approach also sees
METRICS = ['node_coverage', 'gen_precision', 'edge_precision', 'edge_recall', 'edge_f1', 'boundary_accuracy',
           'structural_similarity', 'god_ratio']
ZERO_IF_FAILED = [m for m in METRICS if m != 'god_ratio']  # a failed view has no components to be god components


def dump(g):
    return {'nodes': g.nodes, 'entity_nodes': g.entity_nodes, 'grouping_nodes': g.grouping_nodes, 'edges': g.edges,
            'undirected_edges': g.undirected_edges, 'labels': g.labels, 'notes': g.notes}


def load(d):
    return Graph(nodes=d['nodes'], entity_nodes=d['entity_nodes'], grouping_nodes=d['grouping_nodes'],
                 edges=[tuple(e) for e in d['edges']], undirected_edges=[tuple(e) for e in d['undirected_edges']],
                 labels=d['labels'], notes=d.get('notes', []))


def drawn_view(kind, base, key):
    """(Graph, info) of one system's view, or (None, reason) when it failed."""
    d = os.path.join(base, key)
    if kind == 'slm':
        if not os.path.exists(os.path.join(d, 'view.png')):
            return None, 'no image (the repository failed or was not drawn)'
        code, image = next((os.path.join(d, f) for f in ('view.puml', 'view.py') if os.path.exists(os.path.join(d, f))),
                           None), None
    elif kind == 'baseline':
        mp = os.path.join(d, 'step0_meta.json')
        if not os.path.exists(mp):
            return None, 'no step0_meta.json (the run failed)'
        meta = json.load(open(mp, encoding='utf-8'))
        if not meta.get('success') or not meta.get('image'):
            return None, 'no image (no attempt drew one)'
        code, image = os.path.join(d, f'attempt_{meta["attempts_used"]}.py'), meta['image']
    elif kind == 'released':
        image = os.path.join(base, 'images', key + '.png')
        if not os.path.exists(image):
            return None, 'no image (ArchView released none for this repository)'
        code = os.path.join(base, 'scripts', key + '.py')
        if not os.path.exists(code):
            return None, 'no drawing code released'
    else:
        raise SystemExit(f'unknown system kind {kind!r}')
    try:
        return parse(code, image)
    except DrawnError as e:
        return None, f'drawing code not readable: {e}'[:300]


def build(a):
    keydir = a.out.rstrip('/') + '_key'
    old = None
    if a.add or a.refresh:  # systems that finished later join an existing run: same references, sample and numbering continued
        old = json.load(open(f'{keydir}/key.json', encoding='utf-8'))
        if (old['refs'], old['sample']) != (a.refs, a.sample):
            raise SystemExit(f'--add needs the run\'s own references and sample: {old["refs"]}, {old["sample"]}')
    elif os.path.exists(a.out) or os.path.exists(keydir):
        raise SystemExit(f'{a.out} or {keydir} exists; use a fresh name (or --add to add systems to it)')
    keys = sorted(json.load(open(a.sample, encoding='utf-8'))['sample'])
    no_ref = [k for k in keys if not os.path.exists(os.path.join(a.refs, k + '.json'))]
    if no_ref:
        raise SystemExit(f'{len(no_ref)} repositories of the sample have no reference graph in {a.refs}: {no_ref}')
    systems = {}
    for s in a.system:
        name, rest = s.split('=', 1)
        kind, base = rest.split(':', 1)
        systems[name] = (kind, base)
    redo = None
    if a.refresh:  # only the repositories whose run had failed are read again; every other entry stays as it is
        changed = [s for s, v in systems.items() if old['systems'].get(s) != list(v)]
        if changed:
            raise SystemExit(f'--refresh needs systems already in this run, with the same kind and folder: {changed}')
        redo = {(f['system'], f['repo']) for f in old['failed']
                if f['system'] in systems and f['reason'].startswith('no step0_meta.json')}
        old['failed'] = [f for f in old['failed'] if (f['system'], f['repo']) not in redo]
    elif old and set(systems) & set(old['systems']):
        raise SystemExit(f'already in this run: {sorted(set(systems) & set(old["systems"]))}')
    for d in (f'{a.out}/cases', f'{a.out}/answers', f'{keydir}/graphs'):
        os.makedirs(d, exist_ok=bool(old))
    shutil.copy(os.path.join(HERE, 'ALIGN_PROMPT.md'), os.path.join(a.out, 'ALIGN_PROMPT.md'))
    entries, failed = [], []
    for k in keys:
        ref = from_reference(json.load(open(os.path.join(a.refs, k + '.json'), encoding='utf-8')))
        json.dump(dump(ref), open(f'{keydir}/graphs/reference__{k}.json', 'w'), indent=1, ensure_ascii=False)
        spec = json.load(open(os.path.join(a.specs, k + '.json'), encoding='utf-8'))
        ctx = '; '.join(f'{f}: {spec.get(f, "")}' for f in GIVEN)
        for s, (kind, base) in systems.items():
            if redo is not None and (s, k) not in redo:
                continue
            g, info = drawn_view(kind, base, k)
            if g is None:
                failed.append({'system': s, 'repo': k, 'reason': info})
                continue
            json.dump(dump(g), open(f'{keydir}/graphs/{s}__{k}.json', 'w'), indent=1, ensure_ascii=False)
            entries.append((s, k, ref, g, ctx))
    random.Random(a.seed + (len(old['cases']) if old else 0)).shuffle(entries)
    key = dict(old['cases']) if old else {}
    first = len(key) + 1
    for i, (s, k, ref, g, ctx) in enumerate(entries, first):
        cid = f'case{i:04d}'
        rid = {f'r{j + 1}': n for j, n in enumerate(ref.entity_nodes)}
        pid = {f'p{j + 1}': n for j, n in enumerate(g.entity_nodes)}
        json.dump({'view_context': ctx, 'reference_entities': rid, 'generated_entities': pid},
                  open(f'{a.out}/cases/{cid}.json', 'w'), indent=1, ensure_ascii=False)
        key[cid] = {'system': s, 'repo': k, 'ref_ids': rid, 'pred_ids': pid}
    all_systems = dict(old['systems']) if old else {}
    all_systems.update({s: list(v) for s, v in systems.items()})
    json.dump({'cases': key, 'failed': (old['failed'] if old else []) + failed, 'systems': all_systems,
               'refs': a.refs, 'sample': a.sample, 'seed': a.seed}, open(f'{keydir}/key.json', 'w'), indent=1,
              ensure_ascii=False)
    print(f'{len(entries)} new cases (case{first:04d} on) for {len(keys)} repositories x {len(systems)} systems; '
          f'{len(failed)} failed views '
          f'(scored 0): {sorted({(x["system"], x["repo"]) for x in failed})[:10]}')


def paired(x, y, resamples, seed):
    d = [u - v for u, v in zip(x, y)]
    test = wilcoxon(d, zero_method='pratt', method=PermutationMethod(n_resamples=resamples, random_state=seed)) \
        if any(d) and len(d) > 1 else None  # one pair cannot be tested (a baseline that drew one view)
    return {'n': len(d), 'mean_a': round(float(np.mean(x)), 4), 'mean_b': round(float(np.mean(y)), 4),
            'mean_diff': round(float(np.mean(d)), 4), 'p': 1.0 if test is None else float(test.pvalue),
            'rank_biserial': round(rank_biserial(d), 4)}


def score(a):
    keydir = a.out.rstrip('/') + '_key'
    key = json.load(open(f'{keydir}/key.json', encoding='utf-8'))
    rows, bad = {}, []
    for cid, c in sorted(key['cases'].items()):
        try:
            ref = load(json.load(open(f'{keydir}/graphs/reference__{c["repo"]}.json', encoding='utf-8')))
            pred = load(json.load(open(f'{keydir}/graphs/{c["system"]}__{c["repo"]}.json', encoding='utf-8')))
            al = normalize_alignment(json.load(open(f'{a.out}/answers/{cid}.json', encoding='utf-8')), c['ref_ids'],
                                     c['pred_ids'])
            m, _ = evaluate(ref, pred, al)
        except (OSError, ValueError, KeyError, TypeError) as e:
            bad.append((cid, f'{type(e).__name__}: {e}'[:200]))
            continue
        rows[(c['system'], c['repo'])] = dict(m, valid=True)
    if bad:
        sys.exit(f'{len(bad)} cases without a valid alignment (re-align them before scoring): {bad[:10]}')
    for f in key['failed']:
        rows[(f['system'], f['repo'])] = dict({m: 0.0 for m in ZERO_IF_FAILED}, god_ratio=None, valid=False,
                                              reason=f['reason'])
    systems = list(key['systems'])
    repos = sorted({r for _, r in rows})
    pairs = [tuple(p.split(',')) for p in a.pair]
    for p in pairs:
        if len(p) != 2 or not set(p) <= set(systems):
            sys.exit(f'pair {p} is not two systems of this run ({systems})')
    def mean_of(s, m, valid_only):
        v = [rows[(s, r)][m] for r in repos if rows[(s, r)][m] is not None and (rows[(s, r)]['valid'] or not valid_only)]
        return round(float(np.mean(v)), 4) if v else None
    means = {s: {'valid_views': sum(rows[(s, r)]['valid'] for r in repos),
                 'all_views_failed_0': {m: mean_of(s, m, False) for m in METRICS},
                 'valid_views_only': {m: mean_of(s, m, True) for m in METRICS}} for s in systems}
    out = {'main_all_views_failed_0': {}, 'secondary_valid_views_only': {}}
    for table, both_valid in (('main_all_views_failed_0', False), ('secondary_valid_views_only', True)):
        for m in METRICS:
            tests = []
            for x, y in pairs:
                rs = [r for r in repos if rows[(x, r)][m] is not None and rows[(y, r)][m] is not None
                      and (not both_valid or (rows[(x, r)]['valid'] and rows[(y, r)]['valid']))]
                t = paired([rows[(x, r)][m] for r in rs], [rows[(y, r)][m] for r in rs], a.resamples, a.seed) if rs \
                    else {'n': 0, 'p': 1.0}
                tests.append(dict(t, a=x, b=y))
            for t, p in zip(tests, holm([t['p'] for t in tests])):
                t['p_holm'] = p
            out[table][m] = tests
    json.dump({f'{s}|{r}': v for (s, r), v in rows.items()}, open(f'{keydir}/rows.json', 'w'), indent=1)
    json.dump({'repos_n': len(repos), 'means': means, **out,
               'test': f'Wilcoxon signed-rank, Pratt zeros, sign-flip permutation p ({a.resamples}, seed {a.seed}); '
                       f'Holm over {len(pairs)} pairs per metric'},
              open(f'{keydir}/summary.json', 'w'), indent=1)
    print(f'{len(repos)} repositories; valid views: ' + ', '.join(f'{s} {means[s]["valid_views"]}' for s in systems))
    for m in METRICS:
        for t in out['main_all_views_failed_0'][m]:
            if t['n']:
                print(f"  {m:22s} {t['a']} - {t['b']}: {t['mean_diff']:+.3f} (n={t['n']})  p_holm={t['p_holm']:.3g}  "
                      f"r={t['rank_biserial']:+.2f}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    b = sub.add_parser('build')
    b.add_argument('out')
    b.add_argument('--refs', required=True, help='folder of reference graphs, <key>.json (reference_graphs/BRIEF.md)')
    b.add_argument('--system', action='append', required=True)
    b.add_argument('--sample', default='dataset/split/sample.json')
    b.add_argument('--specs', default='data/specs')
    b.add_argument('--seed', type=int, default=20261128)
    b.add_argument('--add', action='store_true', help='add systems to an existing run')
    b.add_argument('--refresh', action='store_true',
                   help="read again a run's systems' repositories recorded as 'no step0_meta.json' (redone runs)")
    s = sub.add_parser('score')
    s.add_argument('out')
    s.add_argument('--pair', action='append', required=True)
    s.add_argument('--resamples', type=int, default=100_000)
    s.add_argument('--seed', type=int, default=20261128)
    a = ap.parse_args()
    build(a) if a.cmd == 'build' else score(a)


if __name__ == '__main__':
    main()
