"""Rebuilds every table and number of the paper's Results from the logged outcomes in data/, without a model or a GPU,
and checks each against the paper (PASS / FAIL) and each result file against results/expected/.

  1. checks data/ against data/SHA256SUMS
  2. LLM Quality: scores the judges' ratings (evaluation/judge/score.py)           -> results/judge_key/
  3. structural fidelity: scores the alignments (evaluation/graph_metrics/structural.py) -> results/structural_key/
  4. the 12 pairs of ViewSmith and ArchView models (evaluation/pairs.py)          -> results/pairs12.json
  5. ArchView on SLMs (second judged batch, failures) and SSIM (evaluation/archview_slm.py)
                                                                                 -> results/archview_slm.json
  5b. RQ3 efficiency: tokens, GPU hours, energy (evaluation/efficiency.py)     -> results/efficiency.json
  5c. Claude Code (third judged batch, alignments, SSIM; evaluation/claude_code.py) -> results/claude_code.json
  5d. Claude Code with Claude Haiku 4.5 (fourth judged batch; same script) -> results/claude_code_haiku.json
  5e. human evaluation: two blinded raters on 19 repositories (evaluation/human_eval.py) -> results/human_eval.json
  6. the result tables as CSV                                                    -> results/tables/
  7. every number of the paper (paper_numbers.py)                                -> results/report.md

Usage: python reproduce.py            (about 30 minutes; 100,000 resamples per test)
"""
import csv
import hashlib
import json
import os
import re
import shutil
import statistics
import subprocess
import sys
from types import SimpleNamespace

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA, RES, EXP = (os.path.join(ROOT, d) for d in ('data', 'results', os.path.join('results', 'expected')))
sys.path.insert(0, ROOT)
from paper_numbers import BASE, CRIT, DENSE, NUMBERS, SLM, SYS  # noqa: E402

PTS = {'Meets Expectations': 0, 'Partially Meets Expectations': 1, 'Does Not Meet Expectations': 2}
PAIRS = [f'{a},{b}' for a in SLM for b in ('archview_claude35', 'archview_gpt4o', 'archview_deepseek')]
CROSSING = re.compile(r'\bcross(es|ing|ed)?\b|\btangl|\boverlap')  # crossing, tangled or overlapping edges


def step(msg):
    print(f'\n== {msg}', flush=True)


def check_data():
    bad = []
    for line in open(os.path.join(DATA, 'SHA256SUMS'), encoding='utf-8'):
        digest, rel = line.rstrip('\n').split('  ', 1)
        p = os.path.join(DATA, rel)
        if not os.path.exists(p) or hashlib.sha256(open(p, 'rb').read()).hexdigest() != digest:
            bad.append(rel)
    if bad:
        sys.exit(f'{len(bad)} data files differ from data/SHA256SUMS, e.g. {bad[:3]}')
    print('data/ matches data/SHA256SUMS')


def link(src, dst):
    """The scoring scripts read <dir>/cases and <dir>_key side by side: point results/ at data/ without copying."""
    if os.path.lexists(dst):
        os.remove(dst) if os.path.islink(dst) else shutil.rmtree(dst)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    try:
        os.symlink(src, dst, target_is_directory=os.path.isdir(src))
    except OSError:  # no symlinks (e.g. Windows without developer mode)
        shutil.copytree(src, dst) if os.path.isdir(src) else shutil.copy2(src, dst)


def run(*args):
    r = subprocess.run([sys.executable, '-m', *args], cwd=ROOT, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f'{" ".join(args[:2])} failed:\n{r.stdout}\n{r.stderr}')
    return r.stdout


def score_judges():
    link(os.path.join(DATA, 'judge', 'cases'), os.path.join(RES, 'judge', 'cases'))
    os.makedirs(os.path.join(RES, 'judge_key'), exist_ok=True)
    for f in ('key.json', 'missing.json'):
        shutil.copy2(os.path.join(DATA, 'judge_key', f), os.path.join(RES, 'judge_key', f))
    run('evaluation.judge.score', 'results/judge', *sum((['--pair', p] for p in PAIRS), []), '--resamples', '100000')
    return (json.load(open(os.path.join(RES, 'judge_key', f), encoding='utf-8')) for f in ('scores.json', 'summary.json'))


def score_archview_slm():
    """The 14 views drawn by ArchView on SLMs were judged in a separate blind batch; merged with the main scores."""
    link(os.path.join(DATA, 'judge_archview_slm', 'cases'), os.path.join(RES, 'judge_archview_slm', 'cases'))
    os.makedirs(os.path.join(RES, 'judge_archview_slm_key'), exist_ok=True)
    for f in ('key.json', 'missing.json'):
        shutil.copy2(os.path.join(DATA, 'judge_archview_slm_key', f), os.path.join(RES, 'judge_archview_slm_key', f))
    run('evaluation.judge.score', 'results/judge_archview_slm', '--pair', 'base_k2,base_ling', '--resamples', '100000')
    return json.load(open(os.path.join(RES, 'judge_archview_slm_key', 'scores.json'), encoding='utf-8'))


def score_structure():
    link(os.path.join(DATA, 'structural', 'answers'), os.path.join(RES, 'structural', 'answers'))
    os.makedirs(os.path.join(RES, 'structural_key'), exist_ok=True)
    shutil.copy2(os.path.join(DATA, 'structural_key', 'key.json'), os.path.join(RES, 'structural_key', 'key.json'))
    link(os.path.join(DATA, 'structural_key', 'graphs'), os.path.join(RES, 'structural_key', 'graphs'))
    run('evaluation.graph_metrics.structural', 'score', 'results/structural', *sum((['--pair', p] for p in PAIRS), []),
        '--resamples', '100000')
    return (json.load(open(os.path.join(RES, 'structural_key', f), encoding='utf-8')) for f in ('rows.json', 'summary.json'))


def misc_counts(scores):
    key = json.load(open(os.path.join(DATA, 'judge_key', 'key.json'), encoding='utf-8'))
    missing = json.load(open(os.path.join(DATA, 'judge_key', 'missing.json'), encoding='utf-8'))
    not_met = crossing = 0
    for case, m in key.items():
        if m['system'] in DENSE and 'repeat_of' not in m:
            j = json.load(open(os.path.join(DATA, 'judge', 'cases', case, 'judgement.json'), encoding='utf-8'))['Clarity']
            if j['rating'] != 'Meets Expectations':
                not_met += 1
                crossing += bool(CROSSING.search(j['justification'].lower()))
    sizes = {}
    gdir = os.path.join(DATA, 'structural_key', 'graphs')
    for f in os.listdir(gdir):
        s = f.split('__')[0]
        sizes.setdefault(s, []).append(len(json.load(open(os.path.join(gdir, f), encoding='utf-8'))['entity_nodes']))
    av_runs = av_summaries = 0  # ArchView on SLMs: every finished run wrote its repository summary
    for s in BASE:
        for k in os.listdir(os.path.join(DATA, 'views', s)):
            d = os.path.join(DATA, 'views', s, k)
            if os.path.exists(os.path.join(d, 'step0_meta.json')):
                av_runs += 1
                p = os.path.join(d, 'summary.json')
                av_summaries += os.path.exists(p) and bool(json.load(open(p, encoding='utf-8')).get('summary', '').strip())
    design = json.load(open(os.path.join(DATA, 'sample_design.json'), encoding='utf-8'))
    return {'population': design['population'], 'sample_n': design['n'],
            'largest_share_gap': design['largest_share_gap'],
            'slm_views_possible': 4 * len(scores),
            'slm_views_produced': 4 * len(scores) - sum(m['system'] in SLM for m in missing),
            'ge4': {s: sum(sum(scores[r][s]) >= 4 for r in scores) for s in SYS},
            'clarity_not_met': not_met, 'clarity_crossing': crossing,
            'median_components': {s: statistics.median(v) for s, v in sizes.items()},
            'av_runs': av_runs, 'av_summaries': av_summaries}


def ratings(scores):
    out = {}
    for s in SYS:
        out[s] = {}
        for k, c in enumerate(CRIT):
            v = [scores[r][s][k] for r in scores]
            out[s][c] = (v.count(2), v.count(1), v.count(0))
    return out


def tables(C):
    d = os.path.join(RES, 'tables')
    os.makedirs(d, exist_ok=True)

    def write(name, header, rows):
        with open(os.path.join(d, name), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f)
            w.writerow(header)
            w.writerows(rows)
    write('table2_quality.csv', ['system', 'llm_quality', 'clarity', 'completeness', 'consistency', 'failed'],
          [[s, C.quality[s]['llm_quality_total_6'], *(C.quality[s][c] for c in CRIT), C.quality[s]['missing']]
           for s in SYS])
    write('table3_ratings.csv', ['system'] + [f'{c}_{x}' for c in CRIT for x in ('passed', 'partial', 'failed')],
          [[s] + [n for c in CRIT for n in C.ratings[s][c]] for s in SYS])
    write('table4_pairs.csv', ['viewsmith', 'archview', 'delta', 'ci_lo', 'ci_hi', 'p', 'p_holm', 'r'],
          [[x['a'], x['b'], x['mean_diff'], *x['ci95'], x['p'], x['p_holm'], x['r']] for x in C.pairs['llm_quality']])
    m = ['node_coverage', 'gen_precision', 'edge_f1', 'boundary_accuracy', 'structural_similarity']
    P = C.av['per_system']
    write('table2_quality_all.csv', ['system', 'llm_quality', 'clarity', 'completeness', 'consistency'],
          [[s, P[s]['llm_quality'], *(P[s][c] for c in CRIT)] for s in SYS + BASE])
    write('table3_ratings_all.csv', ['system'] + [f'{c}_{x}' for c in CRIT for x in ('passed', 'partial', 'failed')],
          [[s] + [n for c in CRIT for n in P[s][c + '_dist_P_Pa_F']] for s in SYS + BASE])
    write('table5_structural.csv', ['system', *m, 'ssim'], [[s, *(C.structural[s][k] for k in m), P[s]['ssim_failed0']]
                                                            for s in SYS + BASE])
    kinds = ['non-existent import', 'syntax error', 'truncated (token limit)', 'runtime error (wrong API use)',
             'ran, no image']
    write('table_archview_slm_failures.csv', ['system', 'runs', 'views', 'attempts', *kinds],
          [[s, f['runs_finished'], f['views_drawn'], f['attempts'], *(f['attempt_classes'].get(k, 0) for k in kinds)]
           for s, f in C.av['failures'].items()])
    write('table_same_slm.csv', ['viewsmith', 'archview_slm', 'measure', 'delta', 'ci_lo', 'ci_hi', 'p_holm', 'r'],
          [[x['a'], x['b'], k.split('__')[1], x['mean_diff'], *x['ci95'], x['p_holm'], x['r']]
           for k, v in C.av['pairs'].items() if 'same_slm' in k for x in v])
    write('table8_efficiency.csv', ['system', *C.eff['viewsmith']['slm_k2']],
          [[s, *v.values()] for s, v in C.eff['viewsmith'].items()])


def compare_expected(files):
    bad = []
    for name, obj in files.items():
        exp = json.load(open(os.path.join(EXP, name), encoding='utf-8'))
        if json.loads(json.dumps(obj, sort_keys=True)) != exp:
            bad.append(name)
        print(f'  {"PASS" if name not in bad else "FAIL"}  {name}')
    return bad


def main():
    os.makedirs(RES, exist_ok=True)
    step('1. data'); check_data()
    step('2. LLM Quality (judges)'); scores, jsum = score_judges()
    step('3. structural fidelity'); rows, ssum = score_structure()
    step('4. pairs'); run('evaluation.pairs', 'results/judge_key/scores.json', 'results/structural_key/rows.json',
                          'results/pairs12.json')
    pairs = json.load(open(os.path.join(RES, 'pairs12.json'), encoding='utf-8'))
    step('5. ArchView on SLMs and SSIM'); bscores = score_archview_slm()
    merged = {r: {**scores[r], **bscores[r]} for r in scores}
    run('evaluation.claude_code', 'data', 'results/judge_key/scores.json', 'results/structural_key/rows.json',
        'data/ssim/ssim.json', 'results/claude_code.json')
    cc = json.load(open(os.path.join(RES, 'claude_code.json'), encoding='utf-8'))
    run('evaluation.claude_code', 'data', 'results/judge_key/scores.json', 'results/structural_key/rows.json',
        'data/ssim/ssim.json', 'results/claude_code_haiku.json', 'claude_code_haiku', 'results/claude_code.json')
    cch = json.load(open(os.path.join(RES, 'claude_code_haiku.json'), encoding='utf-8'))
    for r in merged:
        merged[r]['claude_code'] = cc['scores'][r]
        merged[r]['claude_code_haiku'] = cch['scores'][r]
    json.dump(merged, open(os.path.join(RES, 'scores_all_systems.json'), 'w', encoding='utf-8'))
    run('evaluation.archview_slm', 'results/scores_all_systems.json', 'results/structural_key/rows.json',
        'data/ssim/ssim.json', 'data/views', 'results/archview_slm.json')
    av = json.load(open(os.path.join(RES, 'archview_slm.json'), encoding='utf-8'))
    run('evaluation.efficiency', 'data', 'results/efficiency.json')
    eff = json.load(open(os.path.join(RES, 'efficiency.json'), encoding='utf-8'))
    run('evaluation.human_eval', '--data', 'data/human_eval', '--out', 'results/human_eval.json')
    human = json.load(open(os.path.join(RES, 'human_eval.json'), encoding='utf-8'))
    C = SimpleNamespace(quality=jsum['means'], ratings=ratings(scores), consistency=jsum['judge_consistency'],
                        friedman={c: v['friedman_p'] for c, v in jsum['secondary_per_criterion'].items() if c != 'as'},
                        pairs=pairs, structural={s: ssum['means'][s]['all_views_failed_0'] for s in SYS},
                        misc=misc_counts(scores), av=av, eff=eff, human=human, scores=merged, cc=cc, cch=cch,
                        sample={r['key']: r for r in csv.DictReader(open(os.path.join(DATA, 'sample.csv'), encoding='utf-8'))})
    for s in BASE:
        C.structural[s] = ssum['means'][s]['all_views_failed_0']
    step('6. tables'); tables(C); print('results/tables/: the result tables as CSV')

    step('7. result files against results/expected/')
    bad_files = compare_expected({
        'judge_scores.json': scores,
        'judge_summary.json': {'means': jsum['means'], 'judge_consistency': jsum['judge_consistency'],
                               'friedman_p': C.friedman},
        'structural_rows.json': {k: v for k, v in rows.items() if k.split('|')[0] in SYS + BASE},
        'structural_means.json': {s: ssum['means'][s] for s in SYS + BASE},
        'pairs12.json': pairs,
        'judge_archview_slm_scores.json': bscores,
        'archview_slm.json': {'failures': av['failures'], 'pairs': av['pairs']},
        'efficiency.json': eff,
        'claude_code.json': cc, 'claude_code_haiku.json': cch, 'human_eval.json': human})

    step('8. every number of the paper')
    lines, fails = [], []
    for nid, where, printed, fn, fmt in NUMBERS:
        try:
            got = fmt(fn(C))
        except Exception as e:  # noqa: BLE001
            got = f'error: {type(e).__name__}: {e}'
        ok = got.replace('-', '−') == printed.replace('-', '−')
        lines.append(f'| {"PASS" if ok else "FAIL"} | {nid} | {where} | {printed} | {got} |')
        if not ok:
            fails.append(f'{nid}: paper {printed}, recomputed {got}')
    verdict = 'PASS' if not fails and not bad_files else 'FAIL'
    with open(os.path.join(RES, 'report.md'), 'w', encoding='utf-8') as f:
        f.write(f'# Reproduction report: {verdict}\n\n{len(NUMBERS) - len(fails)} of {len(NUMBERS)} numbers of the paper '
                f'match; {11 - len(bad_files)} of 11 result files match results/expected/.\n\n'
                '| | number | where | paper | recomputed |\n|---|---|---|---|---|\n' + '\n'.join(lines) + '\n')
    print(f'{len(NUMBERS) - len(fails)} of {len(NUMBERS)} numbers match (results/report.md)')
    for x in fails:
        print('  FAIL', x)
    print(f'\n{verdict}')
    sys.exit(0 if verdict == 'PASS' else 1)


if __name__ == '__main__':
    main()
