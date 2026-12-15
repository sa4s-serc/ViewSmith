"""Human evaluation: two blinded raters, 19 repositories of the sample, four systems per repository shown as views A-D
in a per-repository random order (data/human_eval/key.json).

For every view, each rater (1) agrees or disagrees with each of the judge's three 3Cs ratings, with a justification
when disagreeing, and (2) rates Accuracy and Level of Detail (Meets / Partially Meets / Does Not Meet expectations),
the two human criteria of ArchView's evaluation. A system that produced no view is shown as "no view" and not rated.

Reports: ratings per system and rater; as in ArchView, the share of each rating averaged over both raters; how often each rater agrees with the judge; per-repository comparison of ViewSmith with the others.

Usage: python -m evaluation.human_eval [--data data/human_eval] [--out results/human_eval.json]
"""
import argparse
import json
import os
from collections import Counter, defaultdict


SCORE = {'Meets Expectations': 2, 'Partially Meets Expectations': 1, 'Does Not Meet Expectations': 0}
NAMES = {'slm_k2': 'ViewSmith (K2 Horizon 7B)', 'archview_claude35': 'ArchView (Claude 3.5 Sonnet)',
         'claude_code_haiku': 'Claude Code (Haiku 4.5)', 'base_k2': 'ArchView (K2 Horizon 7B)'}
CRIT = ('clarity', 'completeness', 'consistency')


def load(d):
    key = json.load(open(f'{d}/key.json'))
    raters = {}
    for f in sorted(os.listdir(d)):
        if f.startswith('ratings_') and f.endswith('.json'):
            r = json.load(open(f'{d}/{f}'))
            raters[r['_meta']['rater']] = r
    study = json.load(open(f'{d}/study.json'))
    judge = {(s['id'], v['label']): v.get('judge') for s in study['samples'] for v in s['views']}
    rows = []  # one per rated view: sid, repo, system, and each rater's answers
    for sid, smp in sorted(key['samples'].items()):
        for label, system in sorted(smp['views'].items()):
            answers = {r: raters[r][sid][label] for r in raters}
            if any(a.get('noView') for a in answers.values()):
                continue
            rows.append({'sid': sid, 'repo': smp['repo'], 'label': label, 'system': system,
                         'judge': judge.get((sid, label)), 'answers': answers})
    return key, sorted(raters), rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--data', default='data/human_eval')
    ap.add_argument('--out', default='results/human_eval.json')
    a = ap.parse_args()
    key, raters, rows = load(a.data)
    systems = key['systems']
    out = {'raters': raters, 'views_rated': len(rows), 'per_system': {}, 'judge_agreement': {},
           'pairs': {}}
    raters_data = {r: json.load(open(f'{a.data}/ratings_{r}.json')) for r in raters}

    print(f'{len(rows)} views rated by {", ".join(raters)}\n')
    for crit in ('accuracyRating', 'detailRating'):
        print(f'== {crit}: counts Meets/Partially/DoesNot and mean (0-2) per system and rater')
        for s in systems:
            line = f'  {NAMES[s]:32s}'
            for r in raters:
                v = [SCORE[x['answers'][r][crit]] for x in rows if x['system'] == s]
                c = Counter(v)
                line += f'  {r}: {c[2]:2d}/{c[1]:2d}/{c[0]:2d} mean {sum(v) / len(v):.2f} (n={len(v)})'
                out['per_system'].setdefault(s, {}).setdefault(crit, {})[r] = {
                    'n': len(v), 'meets': c[2], 'partially': c[1], 'does_not': c[0], 'mean': sum(v) / len(v)}
            both = [(SCORE[x['answers'][raters[0]][crit]] + SCORE[x['answers'][raters[1]][crit]]) / 2
                    for x in rows if x['system'] == s]
            out['per_system'][s][crit]['mean_both'] = sum(both) / len(both)
            print(line + f'  | both {sum(both) / len(both):.2f}')
        print()

    print('== As in ArchView: share of Meets / Partially / Does Not Meet, averaged over both raters; a missing view')
    print('   counts as Does Not Meet (it scores 0 in every evaluation)')
    out['consensus'] = {}
    for s_ in systems:
        line = f'  {NAMES[s_]:32s}'
        for crit in ('accuracyRating', 'detailRating'):
            c = Counter()
            for sid, smp in key['samples'].items():
                lab = next(l for l, x in smp['views'].items() if x == s_)
                for r in raters:
                    ans = raters_data[r][sid][lab]
                    c['N' if ans.get('noView') else 'MPN'[2 - SCORE[ans[crit]]]] += 1
            tot = sum(c.values())
            pct = {k: 100 * c[k] / tot for k in 'MPN'}
            out['consensus'].setdefault(s_, {})[crit] = pct
            line += f'  {crit[:-6]:8s} M {pct["M"]:4.1f} P {pct["P"]:4.1f} N {pct["N"]:4.1f}'
        print(line + f'  (repositories {len(key["samples"])})')
    print()

    print('== Agreement with the judge (share of views where the rater agrees with the judge)')
    for r in raters:
        for c in CRIT:
            v = [x['answers'][r][f'{c}Agree'] for x in rows]
            out['judge_agreement'].setdefault(r, {})[c] = sum(v) / len(v)
        print(f'  {r}: ' + '  '.join(f'{c} {out["judge_agreement"][r][c]:.0%}' for c in CRIT))
    dis = [(x['sid'], x['label'], NAMES[x['system']], r, c, x['judge'][c.capitalize()]['rating'] if x['judge'] else '?',
            x['answers'][r][f'{c}Justification']) for x in rows for r in raters for c in CRIT
           if not x['answers'][r][f'{c}Agree']]
    out['judge_disagreements'] = dis
    print(f'  {len(dis)} disagreements:')
    for d in dis:
        print('   ', d)
    print()

    print('== ViewSmith vs each other system, per repository (both raters averaged): higher / equal / lower')
    by = defaultdict(dict)
    for x in rows:
        by[x['sid']][x['system']] = x
    for crit in ('accuracyRating', 'detailRating'):
        for other in systems:
            if other == 'slm_k2':
                continue
            w = t = l = 0
            for sid, d in by.items():
                if 'slm_k2' in d and other in d:
                    m = lambda x: sum(SCORE[x['answers'][r][crit]] for r in raters)
                    w, t, l = w + (m(d['slm_k2']) > m(d[other])), t + (m(d['slm_k2']) == m(d[other])), \
                        l + (m(d['slm_k2']) < m(d[other]))
            out['pairs'].setdefault(crit, {})[other] = {'higher': w, 'equal': t, 'lower': l}
            print(f'  {crit:15s} vs {NAMES[other]:32s} {w}/{t}/{l}')
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    json.dump(out, open(a.out, 'w'), indent=1)


if __name__ == '__main__':
    main()
