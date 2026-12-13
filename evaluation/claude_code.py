"""Claude Code: the general-purpose agent of ArchView's study (Claude Code with Claude 3.5 Sonnet), added as a baseline.

Its views (data/views/claude_code/) are the images released with ArchView's study; their PlantUML source is the
plantuml text chunk that PlantUML embeds in every PNG it writes (the study kept no .puml files). One repository has no
view and scores 0 on every measure, as for every system.

  judged:      a separate blind batch (data/judge_claude_code/), same rubric, judges and slices as the main batch, with
               the 99 views of Claude Code, 8% repeats, and 30 anchors: first copies of the main batch (one per
               repository, drawn at random), judged again to measure the drift between the two batches
  structural:  blind alignment cases (data/structural_claude_code/), same aligner brief; scored with l1.evaluate
  ssim:        data/ssim/ssim_claude_code.json (evaluation/graph_metrics/ssim.py, as for every system)
  pairs:       each ViewSmith SLM against Claude Code on LLM Quality, SSIM and the structural metrics; the tests of
               evaluation/pairs.py (Wilcoxon signed-rank, Pratt zeros, sign-flip p; bootstrap CI; rank-biserial; Holm
               over the 4 pairs of each measure); a failed view, or an undefined metric, counts as 0

Usage: python -m evaluation.claude_code DATA_DIR MAIN_SCORES_JSON STRUCTURAL_ROWS_JSON SSIM_JSON OUT_JSON
                                        [SYSTEM [OTHER_OUT_JSON]]

SYSTEM is claude_code (Sonnet, default) or claude_code_haiku (the same agent and prompt with Claude Haiku 4.5, run on
the 100 repositories with the ArchView script, only the model changed). With OTHER_OUT_JSON (the output for
claude_code), SYSTEM is also compared with Sonnet on every measure.
"""
import json
import os
import statistics
import sys

import numpy as np
from scipy.stats import PermutationMethod, wilcoxon

from evaluation.graph_metrics.l1 import evaluate, normalize_alignment
from evaluation.graph_metrics.structural import METRICS, ZERO_IF_FAILED, load as load_graph
from evaluation.judge.score import PTS, CRITERIA, bootstrap_ci, holm, rank_biserial, weighted_kappa

SYS = 'claude_code'
SLM = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b', 'slm_ling']
STRUCTURAL = ['node_coverage', 'gen_precision', 'edge_f1', 'boundary_accuracy', 'structural_similarity']
RESAMPLES, SEED = 100_000, 20261128


def rated(path):
    j = json.load(open(path, encoding='utf-8'))
    return [PTS[j[c]['rating']] for c in CRITERIA]


def judged(data, keys):
    kd, bd = os.path.join(data, f'judge_{SYS}_key'), os.path.join(data, f'judge_{SYS}', 'cases')
    key = json.load(open(os.path.join(kd, 'key.json'), encoding='utf-8'))
    anchors = json.load(open(os.path.join(kd, 'anchors.json'), encoding='utf-8'))
    j = {c: rated(os.path.join(bd, c, 'judgement.json')) for c in key}
    scores = {k: [0, 0, 0] for k in keys}
    for c, v in key.items():
        if v['system'] == SYS and 'repeat_of' not in v:
            scores[v['repo']] = j[c]
    rep = [(j[c], j[v['repeat_of']]) for c, v in key.items() if 'repeat_of' in v]
    new, old = [], []
    for c, v in key.items():
        if v['system'] == 'anchor' and 'repeat_of' not in v:
            new.append(j[c])
            old.append(rated(os.path.join(data, 'judge', 'cases', anchors[v['repo']]['main_case'], 'judgement.json')))

    def agreement(pairs):
        a, b = np.array([p[0] for p in pairs]), np.array([p[1] for p in pairs])
        return {'n': len(pairs),
                'kappa': {c: round(weighted_kappa(list(a[:, i]), list(b[:, i]), [0, 1, 2]), 2)
                          for i, c in enumerate(CRITERIA)},
                'kappa_total': round(weighted_kappa(list(a.sum(1)), list(b.sum(1)), list(range(7))), 2),
                'mean_a': round(float(a.sum(1).mean()), 2), 'mean_b': round(float(b.sum(1).mean()), 2)}
    drift = agreement(list(zip(new, old)))
    d = [sum(x) - sum(y) for x, y in zip(new, old)]
    t = wilcoxon(d, zero_method='pratt', method=PermutationMethod(n_resamples=RESAMPLES, random_state=SEED))
    drift.update(mean_diff=round(float(np.mean(d)), 2), p=float(t.pvalue))
    return scores, {'repeats': agreement(rep), 'anchors_new_vs_main': drift}


def structural(data):
    kd = os.path.join(data, f'structural_{SYS}_key')
    key = json.load(open(os.path.join(kd, 'key.json'), encoding='utf-8'))
    rows = {}
    for cid, c in sorted(key['cases'].items()):
        ref = load_graph(json.load(open(os.path.join(data, 'structural_key', 'graphs', f'reference__{c["repo"]}.json'),
                                        encoding='utf-8')))
        g = json.load(open(os.path.join(kd, 'graphs', f'{SYS}__{c["repo"]}.json'), encoding='utf-8'))
        al = normalize_alignment(json.load(open(os.path.join(data, f'structural_{SYS}', 'answers', f'{cid}.json'),
                                                encoding='utf-8')), c['ref_ids'], c['pred_ids'])
        m, _ = evaluate(ref, load_graph(g), al)
        rows[c['repo']] = dict(m, valid=True, components=len(g['entity_nodes']))
    for f in key['failed']:
        rows[f['repo']] = dict({m: 0.0 for m in ZERO_IF_FAILED}, god_ratio=None, valid=False)
    return rows


def test(a, b):
    d = [x - y for x, y in zip(a, b)]
    t = wilcoxon(d, zero_method='pratt', method=PermutationMethod(n_resamples=RESAMPLES, random_state=SEED)) \
        if any(d) else None
    return {'mean_a': round(float(np.mean(a)), 4), 'mean_b': round(float(np.mean(b)), 4),
            'mean_diff': round(float(np.mean(d)), 4), 'ci95': [round(v, 4) for v in bootstrap_ci(d, RESAMPLES, SEED)],
            'p': float(t.pvalue) if t else 1.0, 'r': round(float(rank_biserial(d)), 3)}


def main():
    global SYS
    data, main_scores, rows_json, ssim_json, out = sys.argv[1:6]
    SYS = sys.argv[6] if len(sys.argv) > 6 else SYS
    other = json.load(open(sys.argv[7], encoding='utf-8')) if len(sys.argv) > 7 else None
    main_scores = json.load(open(main_scores, encoding='utf-8'))
    keys = sorted(main_scores)
    scores, consistency = judged(data, keys)
    srows = structural(data)
    mrows = json.load(open(rows_json, encoding='utf-8'))
    ssim_main = json.load(open(ssim_json, encoding='utf-8'))
    ssim_cc = json.load(open(os.path.join(data, 'ssim', f'ssim_{SYS}.json'), encoding='utf-8'))

    def val(row, m):
        return 0.0 if (row is None or not row.get('valid')) else (row[m] or 0.0)
    measures = {'llm_quality': (lambda s, k: sum(main_scores[k][s]), lambda k: sum(scores[k])),
                'ssim': (lambda s, k: ssim_main.get(f'{s}|{k}') or 0.0, lambda k: ssim_cc.get(f'{SYS}|{k}') or 0.0),
                **{m: ((lambda s, k, m=m: val(mrows.get(f'{s}|{k}'), m)), (lambda k, m=m: val(srows.get(k), m)))
                   for m in STRUCTURAL}}
    pairs = {}
    for name, (f_slm, f_cc) in measures.items():
        res = [dict(test([f_slm(s, k) for k in keys], [f_cc(k) for k in keys]), a=s, b=SYS) for s in SLM]
        for x, ph in zip(res, holm([x['p'] for x in res])):
            x['p_holm'] = round(float(ph), 4)
        pairs[name] = res
    if other:  # SYSTEM against Sonnet, same repositories, same conventions
        o_rows = other['structural_rows']
        o_ssim = json.load(open(os.path.join(data, 'ssim', 'ssim_claude_code.json'), encoding='utf-8'))
        o_f = {'llm_quality': lambda k: sum(other['scores'][k]),
               'ssim': lambda k: o_ssim.get(f'claude_code|{k}') or 0.0,
               **{m: (lambda k, m=m: val(o_rows.get(k), m)) for m in STRUCTURAL}}
        pairs_other = {name: dict(test([f_cc(k) for k in keys], [o_f[name](k) for k in keys]), a=SYS, b='claude_code')
                       for name, (_, f_cc) in measures.items()}
    n = len(keys)
    summary = {
        'views': sum(r['valid'] for r in srows.values()),
        'llm_quality': round(sum(map(sum, scores.values())) / n, 2),
        **{c: round(sum(v[i] for v in scores.values()) / n, 2) for i, c in enumerate(CRITERIA)},
        **{f'{c}_dist_P_Pa_F': [sum(v[i] == p for v in scores.values()) for p in (2, 1, 0)]
           for i, c in enumerate(CRITERIA)},
        'ge4': sum(sum(v) >= 4 for v in scores.values()),
        'rated_0': sum(sum(v) == 0 for v in scores.values()),
        # table means as structural.py: a failed view 0, a metric undefined for a valid view left out
        **{m: round(float(np.mean([srows[k][m] for k in keys if k in srows and srows[k][m] is not None])), 4)
           for m in STRUCTURAL},
        'ssim_failed0': round(float(np.mean([ssim_cc.get(f'{SYS}|{k}') or 0.0 for k in keys])), 4),
        'median_components': statistics.median(r['components'] for r in srows.values() if r['valid']),
    }
    res = {'scores': scores, 'summary': summary, 'judge_consistency': consistency, 'pairs': pairs,
           'structural_rows': srows}
    if other:
        res['vs_claude_code'] = pairs_other
    json.dump(res, open(out, 'w', encoding='utf-8'), indent=1)


if __name__ == '__main__':
    main()
