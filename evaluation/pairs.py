"""The paper's pairwise comparisons: every ViewSmith model against every ArchView LLM (12 pairs) on LLM Quality and on
the structural metrics. The tests are those of evaluation/judge/score.py: paired differences over the 100
repositories, Wilcoxon signed-rank with Pratt's zeros and a sign-flip permutation p (20,000 flips, fixed seed),
paired bootstrap 95% CI, matched-pairs rank-biserial r, Holm over the 12 pairs of each measure. A failed view, or a
structural metric that is undefined for a view, counts as 0.

Usage: python -m evaluation.pairs SCORES_JSON ROWS_JSON OUT_JSON
"""
import json
import sys

import numpy as np
from scipy.stats import PermutationMethod, wilcoxon

from evaluation.judge.score import bootstrap_ci, holm, rank_biserial

SLM = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b', 'slm_ling']
LLM = ['archview_claude35', 'archview_gpt4o', 'archview_deepseek']
STRUCTURAL = ['node_coverage', 'gen_precision', 'edge_f1', 'structural_similarity']
RESAMPLES, SEED = 100_000, 20261128


def pairs(scores, rows):
    repos = sorted(scores)

    def quality(s, r):
        return sum(scores[r][s])

    def metric(m):
        def f(s, r):
            x = rows.get(f'{s}|{r}')
            return 0.0 if (x is None or not x.get('valid')) else (x[m] or 0.0)
        return f

    perm = PermutationMethod(n_resamples=RESAMPLES, random_state=SEED)
    out = {}
    for name, f in {'llm_quality': quality, **{m: metric(m) for m in STRUCTURAL}}.items():
        res = []
        for a in SLM:
            for b in LLM:
                d = [f(a, r) - f(b, r) for r in repos]
                t = wilcoxon(d, zero_method='pratt', method=perm) if any(d) else None
                res.append({'a': a, 'b': b, 'mean_a': round(float(np.mean([f(a, r) for r in repos])), 4),
                            'mean_b': round(float(np.mean([f(b, r) for r in repos])), 4),
                            'mean_diff': round(float(np.mean(d)), 4),
                            'ci95': [round(v, 4) for v in bootstrap_ci(d, RESAMPLES, SEED)],
                            'p': float(t.pvalue) if t else 1.0, 'r': round(float(rank_biserial(d)), 3)})
        for x, ph in zip(res, holm([x['p'] for x in res])):
            x['p_holm'] = round(float(ph), 4)
        out[name] = res
    return out


if __name__ == '__main__':
    sc, rw, dst = sys.argv[1:4]
    json.dump(pairs(json.load(open(sc)), json.load(open(rw))), open(dst, 'w'), indent=1)
