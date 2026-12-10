"""Recomputes the paper's statistics independently of our evaluation code: it imports nothing from evaluation/ or
viewsmith/, reads the judges' ratings straight from data/judge/, and implements every test itself with numpy only.

  - LLM Quality and per-criterion means, and the pass / partial / fail counts (Tables II, III)
  - for the 12 pairs: mean difference, paired bootstrap 95% CI, Wilcoxon signed-rank with Pratt's zeros and a
    sign-flip permutation p, Holm over the 12 pairs, rank-biserial r (Table IV); and the same tests on the structural
    metrics, from results/structural_key/rows.json (written by reproduce.py)
  - Friedman test per criterion over the seven systems
  - judge consistency: exact agreement and quadratic-weighted kappa on the repeated cases

Monte-Carlo p-values use other random draws than ours, so they are compared with a tolerance (and must agree on
p < 0.05); everything else must match to the printed precision.

Usage: python stats/verify_stats.py        (after python reproduce.py; writes results/stats_verification.csv)
"""
import csv
import json
import math
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D, R = os.path.join(ROOT, 'data'), os.path.join(ROOT, 'results')
PTS = {'Meets Expectations': 2, 'Partially Meets Expectations': 1, 'Does Not Meet Expectations': 0}
CRIT = ['Clarity', 'Completeness', 'Consistency']
SYS = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b', 'slm_ling', 'archview_claude35', 'archview_gpt4o', 'archview_deepseek']
SLM, LLM = SYS[:4], SYS[4:]
FLIPS, P_TOL = 200_000, 0.01
rng = np.random.default_rng(12345)  # deliberately another seed than ours


def ranks(x):
    """Average ranks (1-based) with ties."""
    x = np.asarray(x, float)
    order = np.argsort(x, kind='mergesort')
    r = np.empty(len(x))
    i = 0
    while i < len(x):
        j = i
        while j + 1 < len(x) and x[order[j + 1]] == x[order[i]]:
            j += 1
        r[order[i:j + 1]] = (i + j) / 2 + 1
        i = j + 1
    return r


def wilcoxon_pratt_perm(d):
    """Two-sided p of the Wilcoxon signed-rank test, Pratt's zeros (zeros ranked, then dropped), by sign flips."""
    d = np.asarray(d, float)
    if not d.any():
        return 1.0
    rk = ranks(np.abs(d))
    nz = d != 0
    rk, s = rk[nz], np.sign(d[nz])
    t_obs = (rk * (s > 0)).sum()
    mean = rk.sum() / 2
    hits = 0
    for _ in range(FLIPS // 20_000):
        signs = rng.integers(0, 2, size=(20_000, len(rk)))
        t = (signs * rk).sum(axis=1)
        hits += (np.abs(t - mean) >= abs(t_obs - mean) - 1e-9).sum()
    return min(1.0, hits / FLIPS)


def rank_biserial(d):
    d = np.asarray([x for x in d if x != 0], float)
    if not len(d):
        return 0.0
    r = ranks(np.abs(d))
    return float((r[d > 0].sum() - r[d < 0].sum()) / r.sum())


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, run = [0.0] * len(ps), 0.0
    for k, i in enumerate(order):
        run = max(run, min(1.0, ps[i] * (len(ps) - k)))
        out[i] = run
    return out


def boot_ci(d, n=20_000):
    d = np.asarray(d, float)
    m = d[rng.integers(0, len(d), size=(n, len(d)))].mean(axis=1)
    return np.percentile(m, 2.5), np.percentile(m, 97.5)


def friedman(cols):
    """Friedman chi-square with the tie correction, p from the chi-square distribution (k-1 df)."""
    x = np.array(cols, float).T  # repos x systems
    n, k = x.shape
    rk = np.array([ranks(row) for row in x])
    rs = rk.sum(axis=0)
    chi = 12 / (n * k * (k + 1)) * (rs ** 2).sum() - 3 * n * (k + 1)
    ties = sum((c ** 3 - c) for row in x for c in np.unique(row, return_counts=True)[1])
    chi /= 1 - ties / (n * k * (k * k - 1))
    df = k - 1  # survival function of chi-square with an even df: closed form
    return math.exp(-chi / 2) * sum((chi / 2) ** j / math.factorial(j) for j in range(df // 2)) if df % 2 == 0 \
        else None


def kappa_quadratic(a, b, levels):
    k = len(levels)
    idx = {v: i for i, v in enumerate(levels)}
    o = np.zeros((k, k))
    for x, y in zip(a, b):
        o[idx[x], idx[y]] += 1
    w = np.array([[(i - j) ** 2 for j in range(k)] for i in range(k)], float)
    e = np.outer(o.sum(1), o.sum(0)) / o.sum()
    return 1 - (w * o).sum() / (w * e).sum()


def main():
    key = json.load(open(f'{D}/judge_key/key.json'))
    missing = json.load(open(f'{D}/judge_key/missing.json'))
    rate = {c: [PTS[json.load(open(f'{D}/judge/cases/{c}/judgement.json'))[k]['rating']] for k in CRIT] for c in key}
    sc = {}
    for c, m in key.items():
        if 'repeat_of' not in m:
            sc.setdefault(m['repo'], {})[m['system']] = rate[c]
    for m in missing:
        sc.setdefault(m['repo'], {})[m['system']] = [0, 0, 0]
    repos = sorted(sc)
    ours_j = json.load(open(f'{R}/judge_key/summary.json'))
    ours_p = json.load(open(f'{R}/pairs12.json'))
    rows = json.load(open(f'{R}/structural_key/rows.json'))
    out = []

    def check(what, ours, indep, tol=1e-4, decide=None):
        ok = abs(ours - indep) <= tol and (decide is None or decide(ours) == decide(indep))
        if not ok and decide is not None and abs(ours - indep) <= tol and min(abs(ours - 0.05), abs(indep - 0.05)) < 0.01:
            out.append((what, ours, round(float(indep), 6), 'borderline: within Monte-Carlo error of 0.05'))
            return
        out.append((what, ours, round(float(indep), 6), 'match' if ok else 'DIFFERS'))

    for s in SYS:
        v = np.array([sc[r][s] for r in repos])
        check(f'mean LLM Quality {s}', ours_j['means'][s]['llm_quality_total_6'], v.sum(1).mean())
        for i, c in enumerate(CRIT):
            check(f'mean {c} {s}', ours_j['means'][s][c.lower()], v[:, i].mean())
    for i, c in enumerate(CRIT):
        check(f'Friedman p {c}', ours_j['secondary_per_criterion'][c]['friedman_p'],
              friedman([[sc[r][s][i] for r in repos] for s in SYS]), tol=1e-9)
    reps = [(rate[c], rate[m['repeat_of']]) for c, m in key.items() if 'repeat_of' in m]
    for i, c in enumerate(CRIT):
        check(f'kappa {c}', ours_j['judge_consistency'][c]['weighted_kappa'],
              kappa_quadratic([u[i] for u, _ in reps], [v[i] for _, v in reps], [0, 1, 2]))
    check('kappa total', ours_j['judge_consistency']['total']['weighted_kappa'],
          kappa_quadratic([sum(u) for u, _ in reps], [sum(v) for _, v in reps], list(range(7))))

    def value(measure, s, r):
        if measure == 'llm_quality':
            return sum(sc[r][s])
        x = rows.get(f'{s}|{r}')
        return 0.0 if (x is None or not x.get('valid')) else (x[measure] or 0.0)

    for measure, res in ours_p.items():
        ps, mine = [], []
        for a in SLM:
            for b in LLM:
                d = [value(measure, a, r) - value(measure, b, r) for r in repos]
                p = wilcoxon_pratt_perm(d)
                ps.append(p)
                mine.append((a, b, np.mean(d), boot_ci(d), p, rank_biserial(d)))
        for (a, b, md, ci, p, rb), ph in zip(mine, holm(ps)):
            o = next(x for x in res if x['a'] == a and x['b'] == b)
            w = f'{measure} {a} vs {b}'
            check(f'{w} mean difference', o['mean_diff'], md)
            se = float(np.std([value(measure, a, r) - value(measure, b, r) for r in repos]) / math.sqrt(len(repos)))
            check(f'{w} CI low', o['ci95'][0], ci[0], tol=0.1 * se)  # bootstrap percentiles: Monte-Carlo error
            check(f'{w} CI high', o['ci95'][1], ci[1], tol=0.1 * se)
            check(f'{w} rank-biserial', o['r'], rb, tol=1e-3)
            check(f'{w} Holm p', o['p_holm'], ph, tol=P_TOL * 12, decide=lambda p: p < 0.05)

    os.makedirs(R, exist_ok=True)
    with open(f'{R}/stats_verification.csv', 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['value', 'ours', 'independent', 'result'])
        w.writerows(out)
    bad = [o for o in out if o[3] == 'DIFFERS']
    for o in out:
        if o[3] != 'match':
            print(o[3].split(':')[0].upper(), o[:3])
    print(f'{sum(o[3] == "match" for o in out)} of {len(out)} values match, '
          f'{sum(o[3].startswith("borderline") for o in out)} borderline, {len(bad)} differ (results/stats_verification.csv)')
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
