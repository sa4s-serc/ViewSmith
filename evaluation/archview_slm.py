"""ArchView on SLMs and SSIM: the numbers the paper adds to the main comparison.

  failures:    per SLM, finished runs, drawn views and the outcome of every drawing attempt, read from each run's
               step0_meta.json (data/views/base_*/<key>/)
  per_system:  for the 11 systems, judged means and rating counts, structural means and SSIM (failed views 0)
  pairs:       ViewSmith against ArchView on the same SLM (LLM Quality, SSIM, node coverage, structural similarity),
               and ViewSmith against ArchView on hosted LLMs on SSIM (12 pairs); tests as in evaluation/pairs.py

Usage: python -m evaluation.archview_slm SCORES_JSON ROWS_JSON SSIM_JSON VIEWS_DIR OUT_JSON
       (SCORES_JSON: the scores of both judged batches merged)
"""
import collections
import json
import os
import sys

import numpy as np
from scipy.stats import PermutationMethod, wilcoxon

from evaluation.judge.score import bootstrap_ci, holm, rank_biserial

SYS = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b', 'slm_ling', 'archview_claude35', 'archview_gpt4o', 'archview_deepseek',
       'base_k2', 'base_qwen9b', 'base_qwen4b', 'base_ling']
BASE = ['base_k2', 'base_qwen9b', 'base_qwen4b', 'base_ling']
M = ['node_coverage', 'gen_precision', 'edge_precision', 'edge_recall', 'edge_f1', 'boundary_accuracy',
     'structural_similarity', 'god_ratio']
RESAMPLES, SEED = 100_000, 20261128


def attempt_class(a):
    if a.get('success'):
        return 'drawn'
    e = (a.get('error') or '').strip()
    last = e.splitlines()[-1] if e else ''
    if a.get('finish_reason') == 'length' and 'SyntaxError' in last:
        return 'truncated (token limit)'
    if 'SyntaxError' in last or 'IndentationError' in last:
        return 'syntax error'
    if 'ImportError' in last or 'ModuleNotFoundError' in last:
        return 'non-existent import'
    if 'no output file' in last:
        return 'ran, no image'
    if 'Timeout' in e or 'timed out' in e:
        return 'timeout'
    if not last:
        return 'other'
    return 'runtime error (wrong API use)'


def failures(views):
    out = {}
    for s in BASE:
        runs = drawn = 0
        att, last = collections.Counter(), collections.Counter()
        d = os.path.join(views, s)
        for k in sorted(os.listdir(d)):
            p = os.path.join(d, k, 'step0_meta.json')
            if not os.path.exists(p):
                continue
            m = json.load(open(p, encoding='utf-8'))
            runs += 1
            drawn += bool(m.get('success'))
            A = m.get('attempts', [])
            for a in A:
                att[attempt_class(a)] += 1
            if A and not m.get('success'):
                last[attempt_class(A[-1])] += 1
        out[s] = {'runs_finished': runs, 'views_drawn': drawn, 'attempts': sum(att.values()),
                  'attempt_classes': dict(att.most_common()), 'last_attempt_of_failed_runs': dict(last.most_common())}
    return out


def main(scores_p, rows_p, ssim_p, views, out_p):
    scores = json.load(open(scores_p, encoding='utf-8'))
    rows = json.load(open(rows_p, encoding='utf-8'))
    ss = json.load(open(ssim_p, encoding='utf-8'))
    repos = sorted(scores)

    def q(s, r):
        return sum(scores[r][s])

    def met(m):
        def f(s, r):
            x = rows.get(f'{s}|{r}')
            return 0.0 if (x is None or not x.get('valid')) else (x[m] or 0.0)
        return f

    def ssim0(s, r):
        v = ss.get(f'{s}|{r}')
        return 0.0 if v is None else v

    out = {'failures': failures(views), 'per_system': {}, 'pairs': {}}
    for s in SYS:
        d = {'llm_quality': round(float(np.mean([q(s, r) for r in repos])), 3)}
        for i, c in enumerate(['clarity', 'completeness', 'consistency']):
            v = [scores[r][s][i] for r in repos]
            d[c] = round(float(np.mean(v)), 3)
            d[c + '_dist_P_Pa_F'] = [v.count(2), v.count(1), v.count(0)]
        d['quality_ge4'] = sum(q(s, r) >= 4 for r in repos)
        drawn = ([r for r in repos if os.path.exists(os.path.join(views, s, r, 'view.png'))]
                 if s.startswith('base_') else None)  # the views ArchView on SLMs drew (one of K2's scores 0)
        d['llm_quality_drawn_only'] = round(float(np.mean([q(s, r) for r in drawn])), 3) if drawn else None
        d['structural_valid_views'] = sum(1 for r in repos if rows.get(f'{s}|{r}', {}).get('valid'))
        for m in M:
            d[m] = round(float(np.mean([met(m)(s, r) for r in repos])), 4)
        valid = [r for r in repos if rows.get(f'{s}|{r}', {}).get('valid')]
        d['structural_similarity_valid_only'] = (round(float(np.mean([met('structural_similarity')(s, r) for r in valid])), 4)
                                                 if valid else None)
        vals = [ss.get(f'{s}|{r}') for r in repos]
        d['ssim_views'] = sum(v is not None for v in vals)
        d['ssim_failed0'] = round(float(np.mean([ssim0(s, r) for r in repos])), 4)
        d['ssim_valid_only'] = (round(float(np.mean([v for v in vals if v is not None])), 4)
                                if any(v is not None for v in vals) else None)
        out['per_system'][s] = d

    perm = PermutationMethod(n_resamples=RESAMPLES, random_state=SEED)

    def test(pairs, f):
        res = []
        for a, b in pairs:
            dd = [f(a, r) - f(b, r) for r in repos]
            t = wilcoxon(dd, zero_method='pratt', method=perm) if any(dd) else None
            res.append({'a': a, 'b': b, 'mean_diff': round(float(np.mean(dd)), 4),
                        'ci95': [round(v, 4) for v in bootstrap_ci(dd, RESAMPLES, SEED)],
                        'p': float(t.pvalue) if t else 1.0, 'r': round(float(rank_biserial(dd)), 3)})
        for x, ph in zip(res, holm([x['p'] for x in res])):
            x['p_holm'] = round(float(ph), 4)
        return res

    same = [(f'slm_{m}', f'base_{m}') for m in ['k2', 'qwen9b', 'qwen4b', 'ling']]
    for name, f in {'llm_quality': q, 'ssim': ssim0, 'node_coverage': met('node_coverage'),
                    'structural_similarity': met('structural_similarity')}.items():
        out['pairs'][f'viewsmith_vs_archview_same_slm__{name}'] = test(same, f)
    out['pairs']['viewsmith_vs_archview_hosted__ssim'] = test([(a, b) for a in SYS[:4] for b in SYS[4:7]], ssim0)
    json.dump(out, open(out_p, 'w', encoding='utf-8'), indent=1)


if __name__ == '__main__':
    main(*sys.argv[1:6])
