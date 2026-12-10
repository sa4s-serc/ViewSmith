"""The paper's dataset: a stratified sample of at most 100 of the 329 repositories, drawn once from the specs and the
repository sizes, before any output is scored. Every experiment and every evaluation uses only this sample (the
author's decision, 2026-11-28; there is no dev/test split any more).

Strata (the author's choice): Concern, QAs, Granularity, Architectural Notation (from the spec) and the repository's
size (its tercile of bytes in data/repos_clean, .git left out). Concern, QAs and Notation can hold several values, so a
draw is made by iterative stratification (Sechidis, Tsoumakas and Vlahavas 2011, "On the Stratification of Multi-label
Data", ECML PKDD), the rarest labels placed first so none is lost. Many draws are made (every size from --n-min to
--n-max, --tries seeds each) and the best balanced is kept (rerandomization, Morgan and Rubin 2012, Annals of
Statistics): the smallest largest gap between a label's share in the sample and in all 329, then the smallest mean
gap, then the larger sample. Nothing here reads a generated view, a score or a reference image.

Usage: python -m evaluation.sample <keys.txt> [--n-max 100] [--n-min 90] [--tries 200] [--out dataset/split/sample.json]
"""
import argparse
import json
import os
import random
from collections import Counter

FIELDS = {'Concern': 'concern', 'QAs': 'qa', 'Granularity': 'granularity', 'Architectural Notation': 'notation'}


def items(v):
    return [x.strip() for x in str(v).split(',') if x.strip()]


def repo_bytes(path):
    total = 0
    for root, dirs, files in os.walk(path):
        dirs[:] = [d for d in dirs if d != '.git']
        for f in files:
            p = os.path.join(root, f)
            if os.path.isfile(p) and not os.path.islink(p):
                total += os.path.getsize(p)
    return total


def labels_of(keys, specs, sizes):
    """Every key's label set: one label per spec value, plus its size tercile (small, medium, large)."""
    order = sorted(keys, key=lambda k: (sizes[k], k))
    tercile = {k: ('small', 'medium', 'large')[min(3 * i // len(order), 2)] for i, k in enumerate(order)}
    return {k: {f'{short}:{v}' for field, short in FIELDS.items() for v in items(specs[k].get(field, ''))}
            | {f'size:{tercile[k]}'} for k in keys}


def iterative_stratification(labels, n, seed):
    """Sechidis et al. 2011, Algorithm 1, for two subsets (the sample of n and the rest): returns the sample's keys."""
    rng = random.Random(seed)
    keys = sorted(labels)
    ratio = [n / len(keys), 1 - n / len(keys)]
    want = [n, len(keys) - n]  # examples each subset still wants (whole numbers: an exact size)
    count = Counter(l for k in keys for l in labels[k])
    want_l = [{l: ratio[j] * c for l, c in count.items()} for j in (0, 1)]  # per label
    left, chosen = set(keys), set()
    while left:
        remaining = Counter(l for k in left for l in labels[k])
        if not remaining:  # keys without labels (none here): by the subsets' wishes
            for k in sorted(left):
                j = 0 if want[0] >= want[1] else 1
                if j == 0:
                    chosen.add(k)
                want[j] -= 1
            break
        fewest = min(remaining.values())
        label = rng.choice(sorted(l for l, c in remaining.items() if c == fewest))  # the rarest label first
        for k in rng.sample(sorted(k for k in left if label in labels[k]), remaining[label]):
            best = max(want_l[0][label], want_l[1][label])
            cand = [j for j in (0, 1) if want_l[j][label] == best]
            full = [j for j in (0, 1) if want[j] <= 0]  # a subset that has all its examples takes no more: exact size
            if len(full) == 1:
                cand = [1 - full[0]]
            if len(cand) > 1:  # ties: the subset that wants more examples overall, then at random
                best_total = max(want[j] for j in cand)
                cand = [j for j in cand if want[j] == best_total]
            j = rng.choice(cand)
            if j == 0:
                chosen.add(k)
            left.discard(k)
            want[j] -= 1
            for l in labels[k]:
                want_l[j][l] -= 1
    return sorted(chosen)


def deviation(labels, keys, sample):
    """How far the sample's label shares are from the whole set's: (largest gap, mean gap), in shares."""
    pop, sub = Counter(l for k in keys for l in labels[k]), Counter(l for k in sample for l in labels[k])
    gaps = [abs(pop[l] / len(keys) - sub[l] / len(sample)) for l in pop]
    return max(gaps), sum(gaps) / len(gaps)


def best_sample(labels, n_max, n_min, tries, seed):
    """The best balanced of many draws (rerandomization, Morgan and Rubin 2012): every size n_min..n_max, `tries`
    seeds each; the smallest largest gap wins, then the smallest mean gap, then the larger sample, then the lower
    seed. The rule is fixed in advance and reads only the labels."""
    keys = sorted(labels)
    best = None
    for n in range(n_min, n_max + 1):
        for t in range(tries):
            s = seed + t
            sample = iterative_stratification(labels, n, s)
            dev = deviation(labels, keys, sample)
            rank = (round(dev[0], 6), round(dev[1], 6), -len(sample), s)
            if best is None or rank < best[0]:
                best = (rank, sample, s, dev)
    return best[1], best[2], best[3]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('keys', help='the experiment keys, one per line (runs/<OUT>/keys.txt)')
    ap.add_argument('--n-max', type=int, default=100)
    ap.add_argument('--n-min', type=int, default=90)
    ap.add_argument('--tries', type=int, default=200, help='seeds tried for each size')
    ap.add_argument('--seed', type=int, default=20261128, help='the first seed tried')
    ap.add_argument('--specs', default='data/specs')
    ap.add_argument('--repos', default='data/repos_clean')
    ap.add_argument('--out', default='dataset/split/sample.json')
    a = ap.parse_args()
    keys = sorted(open(a.keys).read().split())
    specs = {k: json.load(open(os.path.join(a.specs, k + '.json'), encoding='utf-8')) for k in keys}
    sizes = {k: repo_bytes(os.path.join(a.repos, k)) for k in keys}
    labels = labels_of(keys, specs, sizes)
    sample, seed, (gap_max, gap_mean) = best_sample(labels, a.n_max, a.n_min, a.tries, a.seed)
    pop, sub = Counter(l for k in keys for l in labels[k]), Counter(l for k in sample for l in labels[k])
    table = {l: {'all': pop[l], 'sample': sub[l], 'share_all': round(pop[l] / len(keys), 4),
                 'share_sample': round(sub[l] / len(sample), 4)} for l in sorted(pop)}
    json.dump({'method': 'iterative stratification (Sechidis et al. 2011), best balanced of many draws (Morgan and '
                         'Rubin 2012)', 'search': {'n': [a.n_min, a.n_max], 'tries_per_n': a.tries,
                                                   'first_seed': a.seed},
               'seed': seed, 'n': len(sample), 'population': len(keys),
               'largest_share_gap': round(gap_max, 4), 'mean_share_gap': round(gap_mean, 4),
               'strata': list(FIELDS) + ['size tercile (bytes, .git left out)'], 'sample': sample, 'labels': table,
               'sizes': sizes}, open(a.out, 'w'), indent=1)
    print(f'{len(sample)} of {len(keys)} repositories (seed {seed}); largest share gap {gap_max:.4f}, mean '
          f'{gap_mean:.4f}; written to {a.out}')
    for l, r in table.items():
        print(f'  {l:38s} {r["all"]:4d} {r["sample"]:4d}   {r["share_all"]:.3f} {r["share_sample"]:.3f}')


if __name__ == '__main__':
    main()
