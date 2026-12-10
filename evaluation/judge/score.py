"""Scores a judged batch (built by build_batch.py) with ArchView's 3Cs points: Meets = 2, Partially = 1, Does Not = 0.

Main result (the author's choice, 2026-11-28): LLM Quality, the total of the three criteria (0-6; also given /6 in
[0, 1]), for each pre-registered pair (--pair A,B: ViewSmith and the baseline on the same model). Per pair: the mean
difference with a paired bootstrap 95% interval, the Wilcoxon signed-rank test with Pratt's handling of zero
differences (as ArchView), its p-value from sign-flip permutations (--resamples, fixed seed: integer scores have many
ties and zeros, where the normal approximation is poor), the matched-pairs rank-biserial effect size (as ArchView),
and Holm's correction over the pairs.

Secondary, as ArchView did it (CodeToDiagram statistics/statistics_paper.py): each criterion on its own; a Friedman
test over all systems, then for each pair a Wilcoxon test with zero_method='pratt' (scipy's default p-value), the
rank-biserial effect, and Bonferroni over the pairs (within a criterion).

Judge consistency: the repeated cases (build_batch --repeat) against their first copy: exact agreement and quadratic-
weighted kappa per criterion and on the total. Only first copies are scored.

A view without a case (missing.json) scores 0 on every criterion, the same for every system. A case without a valid
judgement stops the scoring: re-judge it first.

Usage: python -m evaluation.judge.score BATCH_DIR --pair A,B [--pair C,D ...] [--resamples 100000] [--seed N]
       (reads BATCH_DIR_key/; writes scores.json and summary.json there)
"""
import argparse
import json
import sys

import numpy as np
from scipy.stats import PermutationMethod, friedmanchisquare, rankdata, wilcoxon

PTS = {'Meets Expectations': 2, 'Partially Meets Expectations': 1, 'Does Not Meet Expectations': 0}
CRITERIA = ('Clarity', 'Completeness', 'Consistency')


def rank_biserial(d):
    """Matched-pairs rank-biserial correlation of the differences d (zeros left out), as ArchView computed it."""
    d = np.asarray([x for x in d if x != 0], dtype=float)
    if not len(d):
        return 0.0
    r = rankdata(np.abs(d))
    pos, neg = r[d > 0].sum(), r[d < 0].sum()
    return float((pos - neg) / (pos + neg))


def holm(ps):
    """Holm's step-down adjusted p-values, in the input order."""
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, running = [None] * len(ps), 0.0
    for rank, i in enumerate(order):
        running = max(running, min(1.0, ps[i] * (len(ps) - rank)))
        out[i] = running
    return out


def bootstrap_ci(d, resamples, seed):
    d = np.asarray(d, dtype=float)
    rng = np.random.default_rng(seed)
    means = d[rng.integers(0, len(d), size=(resamples, len(d)))].mean(axis=1)
    return [float(np.percentile(means, 2.5)), float(np.percentile(means, 97.5))]


def weighted_kappa(a, b, levels):
    """Cohen's kappa with quadratic weights between two lists of ratings on the integer scale `levels`."""
    k = len(levels)
    idx = {v: i for i, v in enumerate(levels)}
    o = np.zeros((k, k))
    for x, y in zip(a, b):
        o[idx[x], idx[y]] += 1
    if o.sum() == 0:
        return None
    w = np.array([[(i - j) ** 2 / (k - 1) ** 2 for j in range(k)] for i in range(k)])
    e = np.outer(o.sum(1), o.sum(0)) / o.sum()
    return None if (w * e).sum() == 0 else float(1 - (w * o).sum() / (w * e).sum())


def load(batch):
    kd = batch.rstrip('/') + '_key'
    key = json.load(open(f'{kd}/key.json', encoding='utf-8'))
    missing = json.load(open(f'{kd}/missing.json', encoding='utf-8'))
    judged, errs = {}, []
    for case in key:
        try:
            j = json.load(open(f'{batch}/cases/{case}/judgement.json', encoding='utf-8'))
            judged[case] = [PTS[j[c]['rating']] for c in CRITERIA]
        except (OSError, ValueError, KeyError, TypeError):  # missing, unreadable, an {"error": ...}, an unknown rating
            errs.append(case)
    if errs:
        sys.exit(f'{len(errs)} cases without a valid judgement (re-judge them before scoring): {errs}')
    return kd, key, missing, judged


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('batch')
    ap.add_argument('--pair', action='append', required=True, help='A,B: system A against system B')
    ap.add_argument('--resamples', type=int, default=100_000)
    ap.add_argument('--seed', type=int, default=20261128)
    a = ap.parse_args()
    kd, key, missing, judged = load(a.batch)
    systems = list(dict.fromkeys([m['system'] for m in key.values()] + [m['system'] for m in missing]))
    pairs = [tuple(p.split(',')) for p in a.pair]
    for p in pairs:
        if len(p) != 2 or not set(p) <= set(systems):
            sys.exit(f'pair {p} is not two systems of this batch ({systems})')
    sc = {}
    for case, m in key.items():
        if 'repeat_of' not in m:
            sc.setdefault(m['repo'], {})[m['system']] = judged[case]
    for m in missing:
        sc.setdefault(m['repo'], {})[m['system']] = [0, 0, 0]
    repos = sorted(r for r in sc if all(s in sc[r] for s in systems))
    if len(repos) != len(sc):
        sys.exit(f'repositories without every system: {sorted(set(sc) - set(repos))}')
    json.dump(sc, open(f'{kd}/scores.json', 'w', encoding='utf-8'), indent=1)

    means = {}
    for s in systems:
        v = np.array([sc[r][s] for r in repos])
        means[s] = {'llm_quality_total_6': round(float(v.sum(1).mean()), 4), 'llm_quality_01': round(float(v.sum(1).mean() / 6), 4),
                    **{c.lower(): round(float(v[:, i].mean()), 4) for i, c in enumerate(CRITERIA)},
                    'views_scored_0': int((v.sum(1) == 0).sum()),
                    'missing': sum(m['system'] == s for m in missing)}

    perm = PermutationMethod(n_resamples=a.resamples, random_state=a.seed)
    main_tests = []
    for x, y in pairs:
        d = [sum(sc[r][x]) - sum(sc[r][y]) for r in repos]
        test = wilcoxon(d, zero_method='pratt', method=perm) if any(d) else None
        main_tests.append({'a': x, 'b': y, 'n': len(d), 'mean_diff': round(float(np.mean(d)), 4),
                           'ci95': [round(v, 4) for v in bootstrap_ci(d, a.resamples, a.seed)],
                           'a_better': sum(v > 0 for v in d), 'b_better': sum(v < 0 for v in d),
                           'ties': sum(v == 0 for v in d), 'W': None if test is None else float(test.statistic),
                           'p': 1.0 if test is None else float(test.pvalue), 'rank_biserial': round(rank_biserial(d), 4)})
    for t, p in zip(main_tests, holm([t['p'] for t in main_tests])):
        t['p_holm'] = p

    secondary = {}
    for i, c in enumerate(CRITERIA):
        cols = [[sc[r][s][i] for r in repos] for s in systems]
        try:
            fried = float(friedmanchisquare(*cols).pvalue) if len(systems) >= 3 else None
        except ValueError as e:
            fried = f'not computed: {e}'
        rows = []
        for x, y in pairs:
            d = [sc[r][x][i] - sc[r][y][i] for r in repos]
            p = float(wilcoxon([sc[r][x][i] for r in repos], [sc[r][y][i] for r in repos], zero_method='pratt').pvalue) \
                if any(d) else 1.0
            rows.append({'a': x, 'b': y, 'mean_diff': round(float(np.mean(d)), 4), 'p': p,
                         'p_bonferroni': min(1.0, p * len(pairs)), 'rank_biserial': round(rank_biserial(d), 4)})
        secondary[c] = {'friedman_p': fried, 'pairs': rows}

    reps = [(judged[c], judged[m['repeat_of']]) for c, m in key.items() if 'repeat_of' in m]
    consistency = {'repeats': len(reps)}
    if reps:
        for i, c in enumerate(CRITERIA):
            consistency[c] = {'exact_agreement': round(sum(u[i] == v[i] for u, v in reps) / len(reps), 4),
                              'weighted_kappa': weighted_kappa([u[i] for u, _ in reps], [v[i] for _, v in reps], [0, 1, 2])}
        consistency['total'] = {'exact_agreement': round(sum(sum(u) == sum(v) for u, v in reps) / len(reps), 4),
                                'weighted_kappa': weighted_kappa([sum(u) for u, _ in reps], [sum(v) for _, v in reps],
                                                                 list(range(7)))}

    summary = {'repos_n': len(repos), 'systems': systems, 'means': means,
               'main': {'measure': 'LLM Quality (Clarity + Completeness + Consistency, 0-6)',
                        'test': f'Wilcoxon signed-rank, Pratt zeros, sign-flip permutation p ({a.resamples} resamples, '
                                f'seed {a.seed}); Holm over {len(pairs)} pairs', 'pairs': main_tests},
               'secondary_per_criterion': {'as': 'ArchView: Friedman, Wilcoxon (Pratt), Bonferroni, rank-biserial',
                                           **secondary},
               'judge_consistency': consistency}
    json.dump(summary, open(f'{kd}/summary.json', 'w', encoding='utf-8'), indent=1)

    print(f'{len(repos)} repositories, {len(systems)} systems\n')
    print('| System | LLM Quality /6 | [0,1] | Clarity | Completeness | Consistency | scored 0 |\n|---|---|---|---|---|---|---|')
    for s, m in means.items():
        print(f"| {s} | {m['llm_quality_total_6']:.2f} | {m['llm_quality_01']:.3f} | {m['clarity']:.2f} | "
              f"{m['completeness']:.2f} | {m['consistency']:.2f} | {m['views_scored_0']} |")
    print('\nMain (LLM Quality):')
    for t in main_tests:
        print(f"  {t['a']} - {t['b']}: {t['mean_diff']:+.2f} [{t['ci95'][0]:+.2f}, {t['ci95'][1]:+.2f}]  "
              f"({t['a_better']} better, {t['b_better']} worse, {t['ties']} ties)  p={t['p']:.3g}  "
              f"p_holm={t['p_holm']:.3g}  r={t['rank_biserial']:+.2f}")
    print('\nSecondary (per criterion, as ArchView):')
    for c, v in secondary.items():
        fp = v['friedman_p']
        print(f'  {c}: Friedman p = {fp:.3g}' if isinstance(fp, float) else f'  {c}: Friedman {fp}')
        for t in v['pairs']:
            print(f"    {t['a']} - {t['b']}: {t['mean_diff']:+.2f}  p={t['p']:.3g}  p_bonf={t['p_bonferroni']:.3g}  "
                  f"r={t['rank_biserial']:+.2f}")
    if reps:
        print(f"\nJudge consistency on {len(reps)} repeats: total exact {consistency['total']['exact_agreement']:.2f}, "
              f"kappa {consistency['total']['weighted_kappa']}")


if __name__ == '__main__':
    main()
