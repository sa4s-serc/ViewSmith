"""Every number of the paper's Experimental Setup and Results, as printed, with the value it is recomputed from.

Each entry is (id, where in the paper, printed value, function of the context C built by reproduce.py). A number
passes when the recomputed value, formatted like the printed one, equals it. The context holds:

  C.quality[s]       judged means per system (evaluation/judge/score.py): llm_quality_total_6, clarity, ...
  C.ratings[s][c]    (passed, partially passed, failed) views per criterion
  C.consistency      judge consistency on the repeated cases
  C.friedman[c]      Friedman p per criterion over the seven systems
  C.pairs[m]         the 12 pairs per measure (evaluation/pairs.py)
  C.structural[s]    structural means, failed views as 0 (evaluation/graph_metrics/structural.py)
  C.misc             counts computed in reproduce.py (views produced, views scoring >= 4, clarity comments, sizes)
  C.av               ArchView on SLMs and SSIM (evaluation/archview_slm.py): failures, per_system, pairs
  C.cc, C.cch               Claude Code (evaluation/claude_code.py): summary, judge_consistency, pairs
"""

SYS = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b', 'slm_ling', 'archview_claude35', 'archview_gpt4o', 'archview_deepseek']
DENSE = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b']
SLM = ['slm_k2', 'slm_qwen9b', 'slm_qwen4b', 'slm_ling']
LLM = ['archview_claude35', 'archview_gpt4o', 'archview_deepseek']
BASE = ['base_k2', 'base_qwen9b', 'base_qwen4b', 'base_ling']  # ArchView on the same SLMs
CRIT = ['clarity', 'completeness', 'consistency']


def f2(x): return f'{x:.2f}'
def f1(x): return f'{x:.1f}'
def f3(x): return f'{x:.3f}'
def sgn(x): return f'{x:+.2f}'
def i(x): return str(int(round(x)))


NUMBERS = []


def add(nid, where, printed, fn, fmt):
    NUMBERS.append((nid, where, printed, fn, fmt))


# --- Experimental Setup -------------------------------------------------------------------------------------------
add('setup.population', 'Sec. III Dataset', '329', lambda C: C.misc['population'], i)
add('setup.sample', 'Sec. III Dataset', '100', lambda C: C.misc['sample_n'], i)
# the largest share gap (0.57 points) is no longer printed in the paper (2026-12-02)

# --- Table II: LLM Quality and per-criterion means ------------------------------------------------------------------
T2 = {  # quality, clarity, completeness, consistency, failed
    'slm_k2': ('2.63', '1.21', '0.64', '0.78', '1'), 'slm_qwen9b': ('2.60', '1.25', '0.59', '0.76', '0'),
    'slm_qwen4b': ('2.49', '1.26', '0.48', '0.75', '0'), 'slm_ling': ('1.76', '0.78', '0.44', '0.54', '0'),
    'archview_claude35': ('2.74', '1.38', '0.60', '0.76', '0'), 'archview_gpt4o': ('2.24', '1.06', '0.51', '0.67', '0'),
    'archview_deepseek': ('2.00', '0.97', '0.49', '0.54', '2'),
}
for s, (q, cl, co, cs, fa) in T2.items():
    add(f'table2.{s}.quality', 'Table II', q, lambda C, s=s: C.quality[s]['llm_quality_total_6'], f2)
    for c, v in zip(CRIT, (cl, co, cs)):
        add(f'table2.{s}.{c}', 'Table II', v, lambda C, s=s, c=c: C.quality[s][c], f2)
    add(f'table2.{s}.failed', 'Table II', fa, lambda C, s=s: C.quality[s]['missing'], i)

# --- Ratings per criterion (replication package; cited in Sec. IV-A): passed / partially passed / failed, % of 100 views --------------------------------------------------
T3 = {
    'slm_k2': ((25, 71, 4), (1, 62, 37), (2, 74, 24)), 'slm_qwen9b': ((29, 67, 4), (0, 59, 41), (2, 72, 26)),
    'slm_qwen4b': ((30, 66, 4), (0, 48, 52), (1, 73, 26)), 'slm_ling': ((4, 70, 26), (0, 44, 56), (0, 54, 46)),
    'archview_claude35': ((39, 60, 1), (1, 58, 41), (2, 72, 26)),
    'archview_gpt4o': ((18, 70, 12), (0, 51, 49), (2, 63, 35)),
    'archview_deepseek': ((11, 75, 14), (2, 45, 53), (2, 50, 48)),
}
for s, per in T3.items():
    for c, trio in zip(CRIT, per):
        for j, (lab, v) in enumerate(zip(('P', 'Pa', 'F'), trio)):
            add(f'table3.{s}.{c}.{lab}', 'Ratings per criterion', str(v), lambda C, s=s, c=c, j=j: C.ratings[s][c][j], i)

# --- Table IV: the 12 pairs on LLM Quality --------------------------------------------------------------------------
T4 = [  # (a, b, delta, ci_lo, ci_hi, p_holm, r)
    ('slm_k2', 'archview_claude35', '-0.11', '-0.34', '0.11', '0.638', '-0.13'),
    ('slm_k2', 'archview_gpt4o', '+0.39', '0.15', '0.63', '0.014', '+0.43'),
    ('slm_k2', 'archview_deepseek', '+0.63', '0.37', '0.88', '0.001', '+0.62'),
    ('slm_qwen9b', 'archview_claude35', '-0.14', '-0.39', '0.12', '0.638', '-0.14'),
    ('slm_qwen9b', 'archview_gpt4o', '+0.36', '0.10', '0.62', '0.030', '+0.36'),
    ('slm_qwen9b', 'archview_deepseek', '+0.60', '0.32', '0.88', '0.001', '+0.52'),
    ('slm_qwen4b', 'archview_claude35', '-0.25', '-0.52', '0.02', '0.461', '-0.24'),
    ('slm_qwen4b', 'archview_gpt4o', '+0.25', '-0.02', '0.53', '0.396', '+0.26'),
    ('slm_qwen4b', 'archview_deepseek', '+0.49', '0.21', '0.77', '0.014', '+0.44'),
    ('slm_ling', 'archview_claude35', '-0.98', '-1.22', '-0.74', '0.001', '-0.85'),
    ('slm_ling', 'archview_gpt4o', '-0.48', '-0.73', '-0.23', '0.014', '-0.45'),
    ('slm_ling', 'archview_deepseek', '-0.24', '-0.51', '0.03', '0.461', '-0.20'),
]


def pair(C, m, a, b):
    return next(x for x in C.pairs[m] if x['a'] == a and x['b'] == b)


for a, b, d, lo, hi, ph, r in T4:
    w = f'table4.{a}.{b}'
    add(f'{w}.delta', 'Table VI', d, lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['mean_diff'], sgn)
    add(f'{w}.ci_lo', 'Table VI', lo, lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['ci95'][0], f2)
    add(f'{w}.ci_hi', 'Table VI', hi, lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['ci95'][1], f2)
    add(f'{w}.p_holm', 'Table VI', ph, lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['p_holm'], f3)
    add(f'{w}.r', 'Table VI', r, lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['r'], sgn)
    bold = 'bold' if float(ph) < 0.05 else 'plain'
    add(f'{w}.bold', 'Table VI', bold,
        lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['p_holm'] < 0.05, lambda x: 'bold' if x else 'plain')

# --- Table V: structural metrics ------------------------------------------------------------------------------------
T5 = {  # coverage, precision, edge F1, boundary, similarity
    'slm_k2': ('0.53', '0.64', '0.19', '0.94', '42.1'), 'slm_qwen9b': ('0.54', '0.65', '0.16', '0.94', '41.9'),
    'slm_qwen4b': ('0.56', '0.66', '0.19', '0.95', '43.6'), 'slm_ling': ('0.47', '0.59', '0.11', '0.91', '32.2'),
    'archview_claude35': ('0.53', '0.61', '0.17', '0.97', '39.6'),
    'archview_gpt4o': ('0.49', '0.59', '0.14', '0.96', '38.3'),
    'archview_deepseek': ('0.47', '0.50', '0.14', '0.93', '34.2'),
}
METRICS = ['node_coverage', 'gen_precision', 'edge_f1', 'boundary_accuracy', 'structural_similarity']
for s, vals in T5.items():
    for m, v in zip(METRICS, vals):
        add(f'table5.{s}.{m}', 'Table VII', v, lambda C, s=s, m=m: C.structural[s][m],
            f1 if m == 'structural_similarity' else f2)

# --- RQ1 text -------------------------------------------------------------------------------------------------------
add('rq1.views_produced', 'Sec. IV-A', '399', lambda C: C.misc['slm_views_produced'], i)
add('rq1.views_produced_pct', 'Sec. IV-A', '99.8', lambda C: 100 * C.misc['slm_views_produced'] / 400, lambda x: f'{x:.1f}')
add('rq1.views_possible', 'Sec. IV-A', '400', lambda C: C.misc['slm_views_possible'], i)
add('rq1.quality_min', 'Sec. IV-A', '2.49', lambda C: min(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
add('rq1.quality_max', 'Sec. IV-A', '2.63', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
add('rq1.quality_spread', 'Sec. IV-A', '0.14',
    lambda C: max(C.quality[s]['llm_quality_total_6'] for s in DENSE)
    - min(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
add('rq1.clarity_at_least_partial', 'Sec. IV-A', '96',
    lambda C: min(C.ratings[s]['clarity'][0] + C.ratings[s]['clarity'][1] for s in DENSE), i)
add('rq1.clarity_pass_min', 'Sec. IV-A', '25', lambda C: min(C.ratings[s]['clarity'][0] for s in DENSE), i)
add('rq1.clarity_pass_max', 'Sec. IV-A', '30', lambda C: max(C.ratings[s]['clarity'][0] for s in DENSE), i)
add('rq1.consistency_partial_min', 'Sec. IV-A', '72', lambda C: min(C.ratings[s]['consistency'][1] for s in DENSE), i)
add('rq1.consistency_partial_max', 'Sec. IV-A', '74', lambda C: max(C.ratings[s]['consistency'][1] for s in DENSE), i)
add('rq1.completeness_fail_min', 'Sec. IV-A', '37', lambda C: min(C.ratings[s]['completeness'][2] for s in DENSE), i)
add('rq1.completeness_fail_max', 'Sec. IV-A', '52', lambda C: max(C.ratings[s]['completeness'][2] for s in DENSE), i)
add('rq1.completeness_pass_total', 'Sec. IV-A', '1', lambda C: sum(C.ratings[s]['completeness'][0] for s in DENSE), i)
add('rq1.ge4_min', 'Sec. IV-A', '19', lambda C: min(C.misc['ge4'][s] for s in DENSE), i)
add('rq1.ge4_max', 'Sec. IV-A', '21', lambda C: max(C.misc['ge4'][s] for s in DENSE), i)
add('rq1.ge4_claude', 'Sec. IV-A', '28', lambda C: C.misc['ge4']['archview_claude35'], i)
add('rq1.4b_vs_9b', 'Sec. IV-A', '0.11',
    lambda C: C.quality['slm_qwen9b']['llm_quality_total_6'] - C.quality['slm_qwen4b']['llm_quality_total_6'], f2)
add('rq1.ling_quality', 'Sec. IV-A', '1.76', lambda C: C.quality['slm_ling']['llm_quality_total_6'], f2)
add('rq1.ling_clarity_fail', 'Sec. IV-A', '26', lambda C: C.ratings['slm_ling']['clarity'][2], i)
add('rq1.ling_edge_f1', 'Sec. IV-A', '0.11', lambda C: C.structural['slm_ling']['edge_f1'], f2)
add('rq1.ling_edge_f1_lowest', 'Sec. IV-A', 'lowest',
    lambda C: min(SYS, key=lambda s: C.structural[s]['edge_f1']) == 'slm_ling', lambda x: 'lowest' if x else 'not')

# --- RQ2 text -------------------------------------------------------------------------------------------------------
for a, b, v in (('slm_k2', 'archview_gpt4o', '+0.39'), ('slm_qwen9b', 'archview_gpt4o', '+0.36'),
                ('slm_k2', 'archview_deepseek', '+0.63'), ('slm_qwen9b', 'archview_deepseek', '+0.60'),
                ('slm_k2', 'archview_claude35', '-0.11'), ('slm_qwen9b', 'archview_claude35', '-0.14')):
    add(f'rq2.{a}.{b}', 'Sec. IV-B', v, lambda C, a=a, b=b: pair(C, 'llm_quality', a, b)['mean_diff'], sgn)
for c in CRIT:
    add(f'rq2.friedman.{c}', 'Sec. IV-B', '<0.01', lambda C, c=c: C.friedman[c.capitalize()] < 0.01,
        lambda x: '<0.01' if x else '>=0.01')
add('rq2.clarity_min', 'Sec. IV-B', '1.21', lambda C: min(C.quality[s]['clarity'] for s in DENSE), f2)
add('rq2.clarity_max', 'Sec. IV-B', '1.26', lambda C: max(C.quality[s]['clarity'] for s in DENSE), f2)
add('rq2.clarity_claude', 'Sec. IV-B', '1.38', lambda C: C.quality['archview_claude35']['clarity'], f2)
add('rq2.clarity_pass_claude', 'Sec. IV-B', '39', lambda C: C.ratings['archview_claude35']['clarity'][0], i)
add('rq2.clarity_fail_claude', 'Sec. IV-B', '1', lambda C: C.ratings['archview_claude35']['clarity'][2], i)
add('rq2.clarity_fail_dense', 'Sec. IV-B', '4', lambda C: max(C.ratings[s]['clarity'][2] for s in DENSE), i)
add('rq2.clarity_not_met_views', 'Sec. IV-B', '215', lambda C: C.misc['clarity_not_met'], i)
add('rq2.clarity_crossing_share', 'Sec. IV-B', '53', lambda C: 100 * C.misc['clarity_crossing'] / C.misc['clarity_not_met'], i)

# --- RQ3 text -------------------------------------------------------------------------------------------------------
add('rq3.coverage_min', 'Sec. IV-C', '0.53', lambda C: min(C.structural[s]['node_coverage'] for s in DENSE), f2)
add('rq3.coverage_max', 'Sec. IV-C', '0.56', lambda C: max(C.structural[s]['node_coverage'] for s in DENSE), f2)
add('rq3.precision_min', 'Sec. IV-C', '0.64', lambda C: min(C.structural[s]['gen_precision'] for s in DENSE), f2)
add('rq3.precision_max', 'Sec. IV-C', '0.66', lambda C: max(C.structural[s]['gen_precision'] for s in DENSE), f2)
add('rq3.av_coverage_min', 'Sec. IV-C', '0.47', lambda C: min(C.structural[s]['node_coverage'] for s in LLM), f2)
add('rq3.av_coverage_max', 'Sec. IV-C', '0.53', lambda C: max(C.structural[s]['node_coverage'] for s in LLM), f2)
add('rq3.av_precision_min', 'Sec. IV-C', '0.50', lambda C: min(C.structural[s]['gen_precision'] for s in LLM), f2)
add('rq3.av_precision_max', 'Sec. IV-C', '0.61', lambda C: max(C.structural[s]['gen_precision'] for s in LLM), f2)
add('rq3.precision_vs_deepseek_max_p', 'Sec. IV-C', '0.006',
    lambda C: max(pair(C, 'gen_precision', s, 'archview_deepseek')['p_holm'] for s in DENSE), f3)
add('rq3.sim_k2_vs_deepseek', 'Sec. IV-C', '+8.0',
    lambda C: pair(C, 'structural_similarity', 'slm_k2', 'archview_deepseek')['mean_diff'], lambda x: f'{x:+.1f}')
add('rq3.sim_4b_vs_deepseek', 'Sec. IV-C', '+9.4',
    lambda C: pair(C, 'structural_similarity', 'slm_qwen4b', 'archview_deepseek')['mean_diff'], lambda x: f'{x:+.1f}')
add('rq3.sim_vs_deepseek_max_p', 'Sec. IV-C', '0.013',
    lambda C: max(pair(C, 'structural_similarity', s, 'archview_deepseek')['p_holm']
                  for s in ('slm_k2', 'slm_qwen4b')), f3)
add('rq3.sim_9b_vs_deepseek_ns', 'Sec. IV-C', 'n.s.',
    lambda C: pair(C, 'structural_similarity', 'slm_qwen9b', 'archview_deepseek')['p_holm'] >= 0.05,
    lambda x: 'n.s.' if x else 'significant')
add('rq3.none_vs_claude_gpt4o', 'Sec. IV-C', 'none significant',
    lambda C: all(pair(C, m, s, b)['p_holm'] >= 0.05 for m in ('node_coverage', 'gen_precision', 'edge_f1',
                                                                'structural_similarity')
                  for s in DENSE for b in ('archview_claude35', 'archview_gpt4o')),
    lambda x: 'none significant' if x else 'some significant')
add('rq3.ling_lowest_sim', 'Sec. IV-C', 'lowest',
    lambda C: min(SYS, key=lambda s: C.structural[s]['structural_similarity']) == 'slm_ling',
    lambda x: 'lowest' if x else 'not')
add('rq3.ling_below_claude_gpt4o', 'Sec. IV-C', 'significant',
    lambda C: all(pair(C, 'structural_similarity', 'slm_ling', b)['p_holm'] < 0.05 and
                  pair(C, 'structural_similarity', 'slm_ling', b)['mean_diff'] < 0
                  for b in ('archview_claude35', 'archview_gpt4o')),
    lambda x: 'significant' if x else 'not significant')
add('rq3.edge_f1_max', 'Sec. IV-C', '<0.20', lambda C: max(C.structural[s]['edge_f1'] for s in SYS) < 0.20,
    lambda x: '<0.20' if x else '>=0.20')
add('rq3.completeness_pass_max', 'Sec. IV-C', '2', lambda C: max(C.ratings[s]['completeness'][0] for s in SYS), i)
add('rq3.median_components_min', 'Sec. IV-C', '7', lambda C: min(C.misc['median_components'][s] for s in DENSE), i)
add('rq3.median_components_max', 'Sec. IV-C', '8', lambda C: max(C.misc['median_components'][s] for s in DENSE), i)
add('rq3.median_components_reference', 'Sec. IV-C', '10', lambda C: C.misc['median_components']['reference'], i)

# --- Agreement of the judges ----------------------------------------------------------------------------------------
add('judges.repeats', 'Sec. IV, agreement', '56', lambda C: C.consistency['repeats'], i)
for c, ex, k in (('Clarity', '88', '0.84'), ('Completeness', '82', '0.66'), ('Consistency', '86', '0.76')):
    add(f'judges.{c}.exact', 'Sec. IV, agreement', ex, lambda C, c=c: 100 * C.consistency[c]['exact_agreement'], i)
    add(f'judges.{c}.kappa', 'Sec. IV, agreement', k, lambda C, c=c: C.consistency[c]['weighted_kappa'], f2)
add('judges.total.kappa', 'Sec. IV, agreement', '0.80', lambda C: C.consistency['total']['weighted_kappa'], f2)


# --- ArchView on SLMs and SSIM (added 2026-12-02) -------------------------------------------------------------------
def P(C, s): return C.av['per_system'][s]
def F(C, s): return C.av['failures'][s]
def att(C, s, k): return F(C, s)['attempt_classes'].get(k, 0)
def share(C, s, k): return 100 * att(C, s, k) / F(C, s)['attempts']


T2B = {'base_k2': ('0.30', '0.10', '0.10', '0.10', '84'), 'base_qwen9b': ('0.00', '0.00', '0.00', '0.00', '100'),
       'base_qwen4b': ('0.00', '0.00', '0.00', '0.00', '100'), 'base_ling': ('0.03', '0.01', '0.01', '0.01', '99')}
for s, (q, cl, co, cs, fa) in T2B.items():
    add(f'table2.{s}.quality', 'Table II', q, lambda C, s=s: P(C, s)['llm_quality'], f2)
    for c, v in zip(CRIT, (cl, co, cs)):
        add(f'table2.{s}.{c}', 'Table II', v, lambda C, s=s, c=c: P(C, s)[c], f2)
    add(f'table2.{s}.failed', 'Table II', fa, lambda C, s=s: 100 - P(C, s)['structural_valid_views'], i)

T3B = {'base_k2': ((0, 10, 90), (0, 10, 90), (0, 10, 90)), 'base_ling': ((0, 1, 99), (0, 1, 99), (0, 1, 99)),
       'base_qwen9b': ((0, 0, 100),) * 3, 'base_qwen4b': ((0, 0, 100),) * 3}  # the two Qwen rows share one line
for s, per in T3B.items():
    for c, trio in zip(CRIT, per):
        for j, (lab, v) in enumerate(zip(('P', 'Pa', 'F'), trio)):
            add(f'table3.{s}.{c}.{lab}', 'Table III', str(v),
                lambda C, s=s, c=c, j=j: P(C, s)[c + '_dist_P_Pa_F'][j], i)

T_FAIL = {  # runs, views, attempts, import, syntax, truncated, API, no image
    'base_k2': (100, 16, 283, 82, 51, 15, 113, 6), 'base_qwen9b': (100, 0, 300, 177, 116, 6, 1, 0),
    'base_qwen4b': (100, 0, 300, 175, 97, 12, 16, 0), 'base_ling': (100, 1, 298, 66, 2, 227, 2, 0)}
KINDS = ['non-existent import', 'syntax error', 'truncated (token limit)', 'runtime error (wrong API use)',
         'ran, no image']
for s, v in T_FAIL.items():
    add(f'table4.{s}.runs', 'Table IV', str(v[0]), lambda C, s=s: F(C, s)['runs_finished'], i)
    add(f'table4.{s}.views', 'Table IV', str(v[1]), lambda C, s=s: F(C, s)['views_drawn'], i)
    add(f'table4.{s}.attempts', 'Table IV', str(v[2]), lambda C, s=s: F(C, s)['attempts'], i)
    for k, n in zip(KINDS, v[3:]):
        add(f'table4.{s}.{k}', 'Table IV', str(n), lambda C, s=s, k=k: att(C, s, k), i)


def same(C, m, s):
    return next(x for x in C.av['pairs'][f'viewsmith_vs_archview_same_slm__{m}'] if x['a'] == s)


T_SAME = {'slm_k2': ('+2.35', '+0.46', '+37.8', '+0.53'), 'slm_qwen9b': ('+2.60', '+0.54', '+41.9', '+0.60'),
          'slm_qwen4b': ('+2.49', '+0.56', '+43.6', '+0.60'), 'slm_ling': ('+1.73', '+0.46', '+32.0', '+0.59')}
for s, vals in T_SAME.items():
    for m, v in zip(('llm_quality', 'node_coverage', 'structural_similarity', 'ssim'), vals):
        add(f'table5.{s}.{m}', 'Table V', v, lambda C, s=s, m=m: same(C, m, s)['mean_diff'],
            (lambda x: f'{x:+.1f}') if m == 'structural_similarity' else sgn)
add('table5.p_holm', 'Table V caption', '0.0004',
    lambda C: max(x['p_holm'] for k, v in C.av['pairs'].items() if 'same_slm' in k for x in v), lambda x: f'{x:.4f}')
add('table5.r_min', 'Table V caption', '0.95',
    lambda C: min(x['r'] for k, v in C.av['pairs'].items() if 'same_slm' in k for x in v), lambda x: f'{x:.2f}')

T7B = {'base_k2': ('0.09', '0.08', '0.02', '0.15', '5.0'), 'base_qwen9b': ('0.00', '0.00', '0.00', '0.00', '0.0'),
       'base_qwen4b': ('0.00', '0.00', '0.00', '0.00', '0.0'), 'base_ling': ('0.01', '0.01', '0.00', '0.01', '0.3')}
for s, vals in T7B.items():
    for m, v in zip(METRICS, vals):
        add(f'table7.{s}.{m}', 'Table VII', v, lambda C, s=s, m=m: C.structural[s][m],
            f1 if m == 'structural_similarity' else f2)
SSIM = {'slm_k2': '0.599', 'slm_qwen9b': '0.600', 'slm_qwen4b': '0.602', 'slm_ling': '0.596',
        'archview_claude35': '0.582', 'archview_gpt4o': '0.595', 'archview_deepseek': '0.604',
        'base_k2': '0.087', 'base_qwen9b': '0.000', 'base_qwen4b': '0.000', 'base_ling': '0.006'}
for s, v in SSIM.items():
    add(f'table7.{s}.ssim', 'Table VII', v, lambda C, s=s: P(C, s)['ssim_failed0'], f3)

# RQ1 text on ArchView on SLMs (and the Introduction)
add('rq1.av_runs', 'Sec. IV-A, Intro', '100', lambda C: min(F(C, s)['runs_finished'] for s in BASE), i)
for s, v in (('base_k2', '16'), ('base_ling', '1'), ('base_qwen9b', '0'), ('base_qwen4b', '0')):
    add(f'rq1.av_views.{s}', 'Sec. IV-A, Intro', v, lambda C, s=s: F(C, s)['views_drawn'], i)
add('rq1.av_quality_max', 'Sec. IV-A', '0.30', lambda C: max(P(C, s)['llm_quality'] for s in BASE), f2)
add('rq1.av_summaries', 'Sec. IV-A', 'all', lambda C: C.misc['av_summaries'] == C.misc['av_runs'], lambda x: 'all' if x else 'not all')
add('rq1.av_qwen_import_min', 'Sec. IV-A', '58', lambda C: min(share(C, s, KINDS[0]) for s in ('base_qwen9b', 'base_qwen4b')), i)
add('rq1.av_qwen_import_max', 'Sec. IV-A', '59', lambda C: max(share(C, s, KINDS[0]) for s in ('base_qwen9b', 'base_qwen4b')), i)
add('rq1.av_qwen_syntax_min', 'Sec. IV-A', '32', lambda C: min(share(C, s, KINDS[1]) for s in ('base_qwen9b', 'base_qwen4b')), i)
add('rq1.av_qwen_syntax_max', 'Sec. IV-A', '39', lambda C: max(share(C, s, KINDS[1]) for s in ('base_qwen9b', 'base_qwen4b')), i)
add('rq1.av_ling_truncated', 'Sec. IV-A', '76', lambda C: share(C, 'base_ling', KINDS[2]), i)
add('rq1.av_k2_api', 'Sec. IV-A', '40', lambda C: share(C, 'base_k2', KINDS[3]), i)
add('rq1.av_k2_import', 'Sec. IV-A', '29', lambda C: share(C, 'base_k2', KINDS[0]), i)
add('rq1.av_k2_quality_drawn', 'Sec. IV-A', '1.88', lambda C: P(C, 'base_k2')['llm_quality_drawn_only'], f2)
add('rq1.av_k2_sim_drawn', 'Sec. IV-A', '31.2', lambda C: P(C, 'base_k2')['structural_similarity_valid_only'], f1)

# RQ3 text on SSIM
def sp(C, a, b): return next(x for x in C.av['pairs']['viewsmith_vs_archview_hosted__ssim'] if x['a'] == a and x['b'] == b)
FULL = SLM + LLM[:2]  # systems that draw all 100 views (DeepSeek V2.5 misses two)
add('rq3.ssim_min', 'Sec. IV-C', '0.58', lambda C: min(P(C, s)['ssim_failed0'] for s in FULL), f2)
add('rq3.ssim_max', 'Sec. IV-C', '0.60', lambda C: max(P(C, s)['ssim_failed0'] for s in FULL), f2)
add('rq3.ssim_vs_claude_min', 'Sec. IV-C', '+0.018', lambda C: min(sp(C, s, 'archview_claude35')['mean_diff'] for s in DENSE), lambda x: f'{x:+.3f}')
add('rq3.ssim_vs_claude_max', 'Sec. IV-C', '+0.020', lambda C: max(sp(C, s, 'archview_claude35')['mean_diff'] for s in DENSE), lambda x: f'{x:+.3f}')
add('rq3.ssim_vs_claude_p', 'Sec. IV-C', '0.026', lambda C: max(sp(C, s, 'archview_claude35')['p_holm'] for s in DENSE), f3)
add('rq3.ssim_vs_deepseek_min', 'Sec. IV-C', '-0.002', lambda C: max(sp(C, s, 'archview_deepseek')['mean_diff'] for s in SLM), lambda x: f'{x:+.3f}')
add('rq3.ssim_vs_deepseek_max', 'Sec. IV-C', '-0.008', lambda C: min(sp(C, s, 'archview_deepseek')['mean_diff'] for s in SLM), lambda x: f'{x:+.3f}')
add('rq3.ssim_vs_deepseek_p', 'Sec. IV-C', '0.015', lambda C: max(sp(C, s, 'archview_deepseek')['p_holm'] for s in SLM), f3)
add('rq3.ssim_vs_gpt4o_ns', 'Sec. IV-C', 'n.s.', lambda C: all(sp(C, s, 'archview_gpt4o')['p_holm'] >= 0.05 for s in SLM),
    lambda x: 'n.s.' if x else 'significant')


# --- RQ1 text (restructured 2026-12-02) and RQ3 efficiency ----------------------------------------------------------
add('rq1.av_sim_min', 'Sec. IV-A', '0.0', lambda C: min(C.structural[s]['structural_similarity'] for s in BASE), f1)
add('rq1.av_sim_max', 'Sec. IV-A', '5.0', lambda C: max(C.structural[s]['structural_similarity'] for s in BASE), f1)
add('rq1.av_views_total', 'Sec. IV-A takeaway', '17', lambda C: sum(F(C, s)['views_drawn'] for s in BASE), i)
add('rq1.av_runs_total', 'Sec. IV-A takeaway', '400', lambda C: sum(F(C, s)['runs_finished'] for s in BASE), i)


def V(C, s): return C.eff['viewsmith'][s]


T8 = {'slm_k2': ('25.6', '5.2', '98', '28', '6.5', '0.38'), 'slm_qwen9b': ('30.7', '5.4', '111', '26', '5.3', '0.33'),
      'slm_qwen4b': ('35.0', '11.1', '129', '54', '6.8', '0.35'), 'slm_ling': ('50.4', '32.5', '187', '152', '10.1', '0.42')}
for s, (pt, ct, pm, cm, gh, kwh) in T8.items():
    add(f'table8.{s}.prompt_M', 'Table VIII', pt, lambda C, s=s: V(C, s)['prompt_tokens_total'] / 1e6, f1)
    add(f'table8.{s}.completion_M', 'Table VIII', ct, lambda C, s=s: V(C, s)['completion_tokens_total'] / 1e6, f1)
    add(f'table8.{s}.prompt_median_k', 'Table VIII', pm, lambda C, s=s: V(C, s)['prompt_tokens_median'] / 1e3, i)
    add(f'table8.{s}.completion_median_k', 'Table VIII', cm, lambda C, s=s: V(C, s)['completion_tokens_median'] / 1e3, i)
    add(f'table8.{s}.gpu_hours', 'Table VIII', gh, lambda C, s=s: V(C, s)['gpu_hours'], f1)
# energy is no longer printed in the paper (2026-12-04); efficiency.json still reports it
rng = [('gpu_h_min', '5.3', min, 'gpu_hours', 1, f1), ('gpu_h_max', '6.8', max, 'gpu_hours', 1, f1),
       ('gpu_min_per_view_min', '3', min, 'gpu_hours', 0.6, i), ('gpu_min_per_view_max', '4', max, 'gpu_hours', 0.6, i),
       ('prompt_total_min', '26', min, 'prompt_tokens_total', 1e-6, i), ('prompt_total_max', '35', max, 'prompt_tokens_total', 1e-6, i),
       ('prompt_median_min', '98', min, 'prompt_tokens_median', 1e-3, i), ('prompt_median_max', '129', max, 'prompt_tokens_median', 1e-3, i),
       ('compl_median_min', '26', min, 'completion_tokens_median', 1e-3, i), ('compl_median_max', '54', max, 'completion_tokens_median', 1e-3, i)]
for nid, v, agg, key, scale, fmt in rng:
    add(f'rq3.dense.{nid}', 'Sec. IV-C', v, lambda C, agg=agg, key=key, scale=scale: agg(V(C, s)[key] * scale for s in DENSE), fmt)
add('rq3.ling_gpu_h', 'Sec. IV-C', '10.1', lambda C: V(C, 'slm_ling')['gpu_hours'], f1)
add('rq3.ling_compl_median', 'Sec. IV-C', '152', lambda C: V(C, 'slm_ling')['completion_tokens_median'] / 1e3, i)
add('rq3.av_prompt_median_min', 'Sec. IV-C', '128', lambda C: min(x['prompt_tokens_median'] for x in C.eff['archview_slm'].values()) / 1e3, i)
add('rq3.av_prompt_median_max', 'Sec. IV-C', '146', lambda C: max(x['prompt_tokens_median'] for x in C.eff['archview_slm'].values()) / 1e3, i)


def A(C, s): return C.eff['archview_slm'][s]


T8B = {'base_k2': ('168.2', '5.8', '128', '9', '61.5'), 'base_qwen9b': ('187.8', '7.4', '131', '8', '33.1'),
       'base_qwen4b': ('188.1', '7.6', '132', '10', '22.0'), 'base_ling': ('193.3', '8.2', '146', '16', '9.5')}
for s, (pt, ct, pm, cm, gh) in T8B.items():
    add(f'table8.{s}.gpu_hours', 'Table VIII', gh, lambda C, s=s: A(C, s)['gpu_hours'], f1)
    add(f'table8.{s}.prompt_M', 'Table VIII', pt, lambda C, s=s: A(C, s)['prompt_tokens_total'] / 1e6, f1)
    add(f'table8.{s}.completion_M', 'Table VIII', ct, lambda C, s=s: A(C, s)['completion_tokens_total'] / 1e6, f1)
    add(f'table8.{s}.prompt_median_k', 'Table VIII', pm, lambda C, s=s: A(C, s)['prompt_tokens_median'] / 1e3, i)
    add(f'table8.{s}.completion_median_k', 'Table VIII', cm, lambda C, s=s: A(C, s)['completion_tokens_median'] / 1e3, i)
add('rq3.av_lost_4b', 'Table VIII caption', '19.1', lambda C: C.eff['archview_slm']['base_qwen4b']['interrupted_gpu_hours'], f1)
add('rq3.av_lost_9b', 'Table VIII caption', '7.3', lambda C: C.eff['archview_slm']['base_qwen9b']['interrupted_gpu_hours'], f1)
add('rq3.av_runs', 'Table VIII caption', '100', lambda C: min(A(C, s)['runs'] for s in T8B), i)
add('rq3.av_prompt_total_min', 'Sec. IV-C', '168', lambda C: min(A(C, s)['prompt_tokens_total'] for s in T8B) / 1e6, i)
add('rq3.av_prompt_total_max', 'Sec. IV-C', '193', lambda C: max(A(C, s)['prompt_tokens_total'] for s in T8B) / 1e6, i)
PAIR = {'slm_k2': 'base_k2', 'slm_qwen9b': 'base_qwen9b', 'slm_qwen4b': 'base_qwen4b'}
add('rq3.compl_ratio_min', 'Sec. IV-C', '3', lambda C: min(V(C, a)['completion_tokens_median'] / A(C, b)['completion_tokens_median'] for a, b in PAIR.items()), i)
add('rq3.compl_ratio_max', 'Sec. IV-C', '5', lambda C: max(V(C, a)['completion_tokens_median'] / A(C, b)['completion_tokens_median'] for a, b in PAIR.items()), i)
add('rq3.indexing_share_min', 'Sec. IV-C', '91', lambda C: min(100 * (1 - V(C, s)['view_design_prompt_share']) for s in SLM), i)
add('rq3.indexing_share_max', 'Sec. IV-C', '95', lambda C: max(100 * (1 - V(C, s)['view_design_prompt_share']) for s in SLM), i)
add('rq3.view_prompt_min', 'Sec. IV-C', '21', lambda C: min(V(C, s)['view_design_prompt_median'] for s in SLM) / 1e3, i)
add('rq3.view_prompt_max', 'Sec. IV-C', '22', lambda C: max(V(C, s)['view_design_prompt_median'] for s in SLM) / 1e3, i)
add('rq3.view_compl_min', 'Sec. IV-C', '3', lambda C: min(V(C, s)['view_design_completion_median'] for s in SLM) / 1e3, i)
add('rq3.view_compl_max', 'Sec. IV-C', '5', lambda C: max(V(C, s)['view_design_completion_median'] for s in SLM) / 1e3, i)
add('rq3.det_s_min', 'Sec. IV-C', '1.5', lambda C: min(V(C, s)['deterministic_seconds_median'] for s in SLM), f1)
add('rq3.det_s_max', 'Sec. IV-C', '1.9', lambda C: max(V(C, s)['deterministic_seconds_median'] for s in SLM), f1)

# --- Results merged and tables removed on 2026-12-04 ------------------------------------------------------------------
# RQ1 and RQ2 were merged into RQ1 (Effectiveness), RQ3 became RQ2 (Efficiency). The quality table became Fig. 2 (only
# LLM Quality is printed), the same-SLM difference table and the 12-pair significance table were removed, and the
# Results no longer report significance tests. Numbers that are no longer printed are dropped here; the statistics
# themselves are still computed by evaluation/pairs.py and kept in results/.
DROP_WHERE = {'Table V', 'Table V caption', 'Table VI'}          # same-SLM differences; the 12 pairs
DROP_ID = ('rq1.4b_vs_9b', 'rq1.av_qwen_syntax_', 'rq1.av_k2_import', 'table2.base_', 'table3.base_', 'rq1.clarity_at_least_partial', 'rq1.consistency_partial',
           'rq1.completeness_fail', 'rq1.completeness_pass_total', 'rq1.av_k2_quality_drawn', 'rq1.av_k2_sim_drawn',
           'rq1.av_sim_', 'rq1.av_views_total', 'rq1.av_runs_total', 'rq2.slm_', 'rq2.friedman', 'rq2.clarity_min',
           'rq2.clarity_max', 'rq2.clarity_claude', 'rq2.clarity_fail', 'rq3.precision_vs_deepseek', 'rq3.sim_',
           'rq3.none_vs', 'rq3.ling_lowest_sim', 'rq3.ling_below', 'rq3.completeness_pass_max', 'rq3.ssim_vs_',
           'judges.Clarity', 'judges.Completeness', 'judges.Consistency')
KEEP_T2 = ('.quality',)                                           # Fig. 2 prints LLM Quality only
kept = []
for nid, where, printed, fn, fmt in NUMBERS:
    if where in DROP_WHERE or nid.startswith(DROP_ID):
        continue
    if nid.startswith('table2.') and not nid.endswith(KEEP_T2):
        continue
    kept.append((nid, where, printed, fn, fmt))
NUMBERS[:] = kept
for s, v in T2B.items():                                          # ArchView on SLMs, LLM Quality in Fig. 2
    add(f'fig2.{s}.quality', 'Fig. 2', v[0], lambda C, s=s: P(C, s)['llm_quality'], f2)

# New RQ1 analyses (per repository; C.scores holds the three ratings per system and repository, C.sample the sample)
def Q(C, s, r): return sum(C.scores[r][s])
def mq(C, s, rs): return sum(Q(C, s, r) for r in rs) / len(rs)
def corr(C, a, b):
    rs = sorted(C.scores); x = [Q(C, a, r) for r in rs]; y = [Q(C, b, r) for r in rs]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((p - mx) * (q - my) for p, q in zip(x, y))
    return sxy / (sum((p - mx) ** 2 for p in x) * sum((q - my) ** 2 for q in y)) ** 0.5
def mean_corr(C, pairs): return sum(corr(C, a, b) for a, b in pairs) / len(pairs)
def where_spec(C, field, pred): return [r for r in C.scores if pred(C.sample[r][field])]
def dense_mean(C, rs): return sum(mq(C, s, rs) for s in DENSE) / len(DENSE)


import itertools as _it
add('rq1.k2_vs_claude.wins', 'Sec. IV-A', '26', lambda C: sum(Q(C, 'slm_k2', r) > Q(C, 'archview_claude35', r) for r in C.scores), i)
add('rq1.k2_vs_claude.ties', 'Sec. IV-A', '40', lambda C: sum(Q(C, 'slm_k2', r) == Q(C, 'archview_claude35', r) for r in C.scores), i)
add('rq1.k2_vs_claude.losses', 'Sec. IV-A', '34', lambda C: sum(Q(C, 'slm_k2', r) < Q(C, 'archview_claude35', r) for r in C.scores), i)
add('rq1.same_slm_gain_min', 'Sec. IV-A', '1.73', lambda C: min(same(C, 'llm_quality', s)['mean_diff'] for s in SLM), f2)
add('rq1.same_slm_gain_max', 'Sec. IV-A', '2.60', lambda C: max(same(C, 'llm_quality', s)['mean_diff'] for s in SLM), f2)
add('rq1.hosted_spread', 'Sec. IV-A', '0.74', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in LLM)
    - min(C.quality[s]['llm_quality_total_6'] for s in LLM), f2)
add('rq1.corr_within_viewsmith', 'Sec. IV-A', '0.55', lambda C: mean_corr(C, list(_it.combinations(DENSE, 2))), f2)
add('rq1.corr_within_archview', 'Sec. IV-A', '0.53', lambda C: mean_corr(C, list(_it.combinations(LLM, 2))), f2)
add('rq1.corr_across', 'Sec. IV-A', '0.35', lambda C: mean_corr(C, list(_it.product(DENSE, LLM))), f2)
add('rq1.better_of_k2_claude', 'Sec. IV-A', '3.09',
    lambda C: sum(max(Q(C, 'slm_k2', r), Q(C, 'archview_claude35', r)) for r in C.scores) / len(C.scores), f2)
for nid, field, pred, n, vs, cl in (
        ('high', 'granularity', lambda v: v == 'high', '55', '2.86', '2.78'),
        ('deployment', 'concern', lambda v: 'deployment' in v, '31', '2.67', '2.61'),
        ('medium', 'granularity', lambda v: v == 'medium', '38', '2.25', '2.82')):
    add(f'rq1.spec.{nid}.n', 'Sec. IV-A', n, lambda C, f=field, p=pred: len(where_spec(C, f, p)), i)
    add(f'rq1.spec.{nid}.viewsmith', 'Sec. IV-A', vs, lambda C, f=field, p=pred: dense_mean(C, where_spec(C, f, p)), f2)
    add(f'rq1.spec.{nid}.claude', 'Sec. IV-A', cl,
        lambda C, f=field, p=pred: mq(C, 'archview_claude35', where_spec(C, f, p)), f2)
add('rq1.zero.dense', 'Sec. IV-A', '1', lambda C: max(sum(Q(C, s, r) == 0 for r in C.scores) for s in DENSE)
    if min(sum(Q(C, s, r) == 0 for r in C.scores) for s in DENSE) == 1 else -1, i)
add('rq1.zero.gpt4o', 'Sec. IV-A', '4', lambda C: sum(Q(C, 'archview_gpt4o', r) == 0 for r in C.scores), i)
add('rq1.zero.deepseek', 'Sec. IV-A', '12', lambda C: sum(Q(C, 'archview_deepseek', r) == 0 for r in C.scores), i)
add('rq1.k2_fewest_fails', 'Sec. IV-A', 'fewest', lambda C: all(
    min(SYS, key=lambda s: C.ratings[s][c][2]) == 'slm_k2' for c in ('completeness', 'consistency')),
    lambda x: 'fewest' if x else 'not')
add('rq1.single_marks', 'Table III', 'best/worst',  # the green and red cells: P and F columns, 7 systems
    lambda C: [(c, j, sorted(s for s in SYS if C.ratings[s][c][j] == agg(C.ratings[x][c][j] for x in SYS)))
               for c in CRIT for j, agg in ((0, max), (0, min), (2, min), (2, max))] == MARKS,
    lambda x: 'best/worst' if x else 'marks differ')
MARKS = [('clarity', 0, ['archview_claude35']), ('clarity', 0, ['slm_ling']), ('clarity', 2, ['archview_claude35']),
         ('clarity', 2, ['slm_ling']),
         ('completeness', 0, ['archview_deepseek']),
         ('completeness', 0, sorted(['slm_qwen9b', 'slm_qwen4b', 'slm_ling', 'archview_gpt4o'])),
         ('completeness', 2, ['slm_k2']), ('completeness', 2, ['slm_ling']),
         ('consistency', 0, sorted(['slm_k2', 'slm_qwen9b', 'archview_claude35', 'archview_gpt4o', 'archview_deepseek'])),
         ('consistency', 0, ['slm_ling']), ('consistency', 2, ['slm_k2']), ('consistency', 2, ['archview_deepseek'])]
# (ties of more than two systems, at 0-2% passed, are left unmarked in the table)

# --- Discussion (added 2026-12-04): reuses RQ1/RQ2 numbers -------------------------------------------------------------
add('disc.same_slm_gain_min', 'Sec. V', '1.73', lambda C: min(same(C, 'llm_quality', s)['mean_diff'] for s in SLM), f2)
add('disc.same_slm_gain_max', 'Sec. V', '2.60', lambda C: max(same(C, 'llm_quality', s)['mean_diff'] for s in SLM), f2)
add('disc.4b_vs_9b', 'Sec. V', '0.11',
    lambda C: C.quality['slm_qwen9b']['llm_quality_total_6'] - C.quality['slm_qwen4b']['llm_quality_total_6'], f2)
add('disc.hosted_spread', 'Sec. V', '0.74', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in LLM)
    - min(C.quality[s]['llm_quality_total_6'] for s in LLM), f2)
add('disc.better_of', 'Sec. V', '3.09',
    lambda C: sum(max(Q(C, 'slm_k2', r), Q(C, 'archview_claude35', r)) for r in C.scores) / len(C.scores), f2)
add('disc.k2', 'Sec. V', '2.63', lambda C: C.quality['slm_k2']['llm_quality_total_6'], f2)
add('disc.claude', 'Sec. V', '2.74', lambda C: C.quality['archview_claude35']['llm_quality_total_6'], f2)
add('disc.indexing_min', 'Sec. V', '91', lambda C: min(100 * (1 - V(C, s)['view_design_prompt_share']) for s in SLM), i)
add('disc.indexing_max', 'Sec. V', '95', lambda C: max(100 * (1 - V(C, s)['view_design_prompt_share']) for s in SLM), i)

# --- Abstract, Introduction and Conclusion (reframed 2026-12-04) --------------------------------------------------------
for part in ('intro', 'conclusion'):  # the abstract (rewritten 2026-12-06) prints only the GPU minutes per view
    W = {'intro': 'Sec. I', 'conclusion': 'Sec. VIII'}[part]
    add(f'{part}.quality_min', W, '2.49', lambda C: min(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
    add(f'{part}.quality_max', W, '2.63', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
    add(f'{part}.hosted_min', W, '2.00', lambda C: min(C.quality[s]['llm_quality_total_6'] for s in LLM), f2)
    add(f'{part}.hosted_max', W, '2.74', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in LLM), f2)
    add(f'{part}.gain_min', W, '1.73', lambda C: min(same(C, 'llm_quality', s)['mean_diff'] for s in SLM), f2)
    add(f'{part}.gain_max', W, '2.60', lambda C: max(same(C, 'llm_quality', s)['mean_diff'] for s in SLM), f2)
    add(f'{part}.dense_spread', W, '0.14', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in DENSE)
        - min(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
    add(f'{part}.gpu_min_min', W, '3', lambda C: min(V(C, s)['gpu_hours'] * 0.6 for s in DENSE), i)
    add(f'{part}.gpu_min_max', W, '4', lambda C: max(V(C, s)['gpu_hours'] * 0.6 for s in DENSE), i)
for part in ('intro', 'conclusion'):
    W = {'intro': 'Sec. I', 'conclusion': 'Sec. VIII'}[part]
    add(f'{part}.precision_min', W, '0.64', lambda C: min(C.structural[s]['gen_precision'] for s in DENSE), f2)
    add(f'{part}.precision_max', W, '0.66', lambda C: max(C.structural[s]['gen_precision'] for s in DENSE), f2)
    add(f'{part}.av_precision_min', W, '0.50', lambda C: min(C.structural[s]['gen_precision'] for s in LLM), f2)
    add(f'{part}.av_precision_max', W, '0.61', lambda C: max(C.structural[s]['gen_precision'] for s in LLM), f2)
# abstract (rewritten 2026-12-06)
add('abstract.k2_quality', 'Abstract', '2.63', lambda C: C.quality['slm_k2']['llm_quality_total_6'], f2)
add('abstract.claude', 'Abstract', '2.74', lambda C: C.quality['archview_claude35']['llm_quality_total_6'], f2)
add('abstract.gpt4o', 'Abstract', '2.24', lambda C: C.quality['archview_gpt4o']['llm_quality_total_6'], f2)
add('abstract.k2_precision', 'Abstract', '0.64', lambda C: C.structural['slm_k2']['gen_precision'], f2)
add('abstract.hosted_precision_max', 'Abstract', '0.61', lambda C: max(C.structural[s]['gen_precision'] for s in LLM), f2)
add('abstract.mean_gain', 'Abstract', '2.3', lambda C: sum(same(C, 'llm_quality', s)['mean_diff'] for s in SLM) / len(SLM), lambda x: f'{x:.1f}')
add('abstract.dense_spread', 'Abstract', '0.14', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in DENSE)
    - min(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
add('abstract.k2_prompt_median', 'Abstract', '98', lambda C: V(C, 'slm_k2')['prompt_tokens_median'] / 1e3, i)
add('abstract.k2_indexing', 'Abstract', '91', lambda C: 100 * (1 - V(C, 'slm_k2')['view_design_prompt_share']), i)
add('abstract.k2_min_per_view', 'Abstract', '4', lambda C: V(C, 'slm_k2')['gpu_hours'] * 0.6, i)
add('intro.best_quality', 'Sec. I', '2.63', lambda C: C.quality['slm_k2']['llm_quality_total_6'], f2)
add('intro.best_is_max', 'Sec. I', 'slm_k2', lambda C: max(DENSE + ['slm_ling'], key=lambda s: C.quality[s]['llm_quality_total_6']), str)
add('intro.claude', 'Sec. I', '2.74', lambda C: C.quality['archview_claude35']['llm_quality_total_6'], f2)
add('intro.gpt4o', 'Sec. I', '2.24', lambda C: C.quality['archview_gpt4o']['llm_quality_total_6'], f2)
add('intro.k2_precision', 'Sec. I', '0.64', lambda C: C.structural['slm_k2']['gen_precision'], f2)
add('intro.hosted_precision_max', 'Sec. I', '0.61', lambda C: max(C.structural[s]['gen_precision'] for s in LLM), f2)
add('intro.mean_gain', 'Sec. I', '2.3', lambda C: sum(same(C, 'llm_quality', s)['mean_diff'] for s in SLM) / len(SLM), lambda x: f'{x:.1f}')
add('intro.dense_spread', 'Sec. I', '0.14', lambda C: max(C.quality[s]['llm_quality_total_6'] for s in DENSE)
    - min(C.quality[s]['llm_quality_total_6'] for s in DENSE), f2)
add('intro.min_per_view', 'Sec. I', '4', lambda C: sum(V(C, s)['gpu_hours'] * 0.6 for s in DENSE) / len(DENSE), i)
add('intro.indexing_over', 'Sec. I', '90', lambda C: 90 if min(100 * (1 - V(C, s)['view_design_prompt_share']) for s in SLM) > 90 else 0, i)

def _loc():
    import csv as _csv, os as _os
    f = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'data', 'sample_loc.csv')
    return sorted(int(r['loc']) for r in _csv.DictReader(open(f, encoding='utf-8')))
add('setup.loc_max_k', 'Sec. III', '804', lambda C: _loc()[-1] / 1e3, i)
add('setup.loc_median_k', 'Sec. III', '3.5', lambda C: (_loc()[49] + _loc()[50]) / 2 / 1e3, lambda x: f'{x:.1f}')

NUMBERS[:] = [n for n in NUMBERS if not n[0].startswith('disc.')]  # Discussion cites no numbers (2026-12-07)
# Conclusion shortened 2026-12-09: only the minutes per view remain
NUMBERS[:] = [n for n in NUMBERS if not n[0].startswith('conclusion.')]
add('conclusion.min_per_view', 'Sec. VIII', '4', lambda C: sum(V(C, s)['gpu_hours'] * 0.6 for s in DENSE) / len(DENSE), i)
# Discussion rewritten 2026-12-09: cites the same-SLM gain, the dense spread and the better-of-two mean
add('discussion.better_of', 'Sec. V', '3.09',
    lambda C: sum(max(Q(C, 'slm_k2', r), Q(C, 'archview_claude35', r)) for r in C.scores) / len(C.scores), f2)

# Added 2026-12-11: numbers the check did not yet cover
def _k2_largest7_hours():
    """Wall-clock hours of ArchView's second K2 Horizon run, which processed the seven largest repositories."""
    import json as _json, os as _os
    f = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'data', 'telemetry', 'runs.jsonl')
    rows = [_json.loads(l) for l in open(f, encoding='utf-8') if l.strip()]
    parts = [r for r in rows if r['tag'] == 'k2-horizon-7b-bf16-nothink' and r['part'] == 'baseline']
    assert len(parts) == 2, parts
    return parts[1]['wall_s'] / 3600
add('rq3.av_k2_largest7_hours', 'Sec. IV-C', '46', lambda C: _k2_largest7_hours(), i)
# "a fifth to a seventh of its total": ViewSmith's total prompt tokens over ArchView's, same SLM
add('rq3.av_prompt_total_ratio_min', 'Sec. IV-C', '5',
    lambda C: min(A(C, b)['prompt_tokens_total'] / V(C, a)['prompt_tokens_total'] for a, b in PAIR.items()), i)
add('rq3.av_prompt_total_ratio_max', 'Sec. IV-C', '7',
    lambda C: max(A(C, b)['prompt_tokens_total'] / V(C, a)['prompt_tokens_total'] for a, b in PAIR.items()), i)
add('threats.kappa_min', 'Sec. VII', '0.66', lambda C: min(C.consistency[c]['weighted_kappa'] for c in ('Clarity', 'Completeness', 'Consistency')), f2)
add('threats.kappa_max', 'Sec. VII', '0.84', lambda C: max(C.consistency[c]['weighted_kappa'] for c in ('Clarity', 'Completeness', 'Consistency')), f2)
add('rq1.configurations', 'Sec. IV-A', 'twelve', lambda C: len(SYS) + len(BASE) + 1, lambda x: {12: 'twelve'}.get(x, str(x)))

# --- Claude Code (third judged batch, evaluation/claude_code.py) ---------------------------------------------------
CC = lambda C: C.cc['summary']  # noqa: E731
for c, trio in zip(CRIT, ((13, 67, 20), (9, 69, 22), (5, 69, 26))):
    for j, (lab, v) in enumerate(zip(('P', 'Pa', 'F'), trio)):
        add(f'table3.claude_code.{c}.{lab}', 'Table III', str(v),
            lambda C, c=c, j=j: CC(C)[c.capitalize() + '_dist_P_Pa_F'][j], i)
for m, v, fmt in (('node_coverage', '0.63', f2), ('gen_precision', '0.63', f2), ('edge_f1', '0.14', f2),
                  ('boundary_accuracy', '0.97', f2), ('structural_similarity', '35.2', f1), ('ssim_failed0', '0.515', f3)):
    add(f'table5.claude_code.{m}', 'Table V', v, lambda C, m=m: CC(C)[m], fmt)
add('rq1.cc_quality', 'Sec. IV-A', '2.59', lambda C: CC(C)['llm_quality'], f2)
add('rq1.cc_completeness_pass', 'Sec. IV-A', '9', lambda C: CC(C)['Completeness_dist_P_Pa_F'][0], i)
add('rq1.cc_clarity_fail', 'Sec. IV-A', '20', lambda C: CC(C)['Clarity_dist_P_Pa_F'][2], i)
add('rq1.cc_median_components', 'Sec. IV-A', '18', lambda C: CC(C)['median_components'], i)
add('rq1.cc_coverage', 'Sec. IV-A', '0.63', lambda C: CC(C)['node_coverage'], f2)
add('rq1.cc_precision', 'Sec. IV-A', '0.63', lambda C: CC(C)['gen_precision'], f2)
add('rq1.cc_ssim', 'Sec. IV-A', '0.52', lambda C: CC(C)['ssim_failed0'], f2)
add('rq1.cc_more_than_twice', 'Sec. IV-A', 'more than twice',
    lambda C: CC(C)['median_components'] / max(C.misc['median_components'][s] for s in DENSE),
    lambda x: 'more than twice' if x > 2 else f'{x:.2f}x')
add('setup.cc_anchors', 'Sec. III', '30', lambda C: C.cc['judge_consistency']['anchors_new_vs_main']['n'], i)
add('setup.cc_anchor_drift', 'Sec. III', '0.03', lambda C: abs(C.cc['judge_consistency']['anchors_new_vs_main']['mean_diff']), f2)

# --- Claude Code with Claude Haiku 4.5 (fourth judged batch, same script) ------------------------------------------
CCH = lambda C: C.cch['summary']  # noqa: E731
for c, trio in zip(CRIT, ((28, 59, 13), (4, 67, 29), (5, 74, 21))):
    for j, (lab, v) in enumerate(zip(('P', 'Pa', 'F'), trio)):
        add(f'table3.claude_code_haiku.{c}.{lab}', 'Table III', str(v),
            lambda C, c=c, j=j: CCH(C)[c.capitalize() + '_dist_P_Pa_F'][j], i)
for m, v, fmt in (('node_coverage', '0.55', f2), ('gen_precision', '0.59', f2), ('edge_f1', '0.16', f2),
                  ('boundary_accuracy', '0.93', f2), ('structural_similarity', '36.0', f1), ('ssim_failed0', '0.506', f3)):
    add(f'table5.claude_code_haiku.{m}', 'Table V', v, lambda C, m=m: CCH(C)[m], fmt)

# --- Motivation: pilot study of ArchView on SLMs, 10 random repositories (data/pilot_repos.json) --------------------
def _pilot():
    import collections, json, os
    from evaluation.archview_slm import attempt_class
    d = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'data')
    repos = json.load(open(os.path.join(d, 'pilot_repos.json'), encoding='utf-8'))
    out = {}
    for s in BASE:
        att, drawn = collections.Counter(), 0
        for k in repos:
            m = json.load(open(os.path.join(d, 'views', s, k, 'step0_meta.json'), encoding='utf-8'))
            drawn += bool(m.get('success'))
            att.update(attempt_class(a) for a in m.get('attempts', []))
        out[s] = {'repos': len(repos), 'drawn': drawn, 'attempts': sum(att.values()), 'share': {c: 100 * v / sum(att.values()) for c, v in att.items()}}
    return out


P4 = lambda: _pilot()['base_qwen4b']  # noqa: E731  the pilot uses Qwen3.5 4B
add('motiv.pilot_repos', 'Sec. II', '10', lambda C: P4()['repos'], i)
add('motiv.pilot_views', 'Sec. II', 'None', lambda C: P4()['drawn'], lambda x: {0: 'None'}.get(x, str(x)))
add('motiv.pilot_attempts', 'Sec. II', '30', lambda C: P4()['attempts'], i)
add('motiv.pilot_import', 'Sec. II', '67', lambda C: P4()['share']['non-existent import'], i)
add('motiv.pilot_syntax', 'Sec. II', '27', lambda C: P4()['share']['syntax error'], i)

# human evaluation (Table: human ratings, averaged over both raters; results/human_eval.json)
H = lambda C, s, c, k: C.human['consensus'][s][c][k]  # noqa: E731
for _s in ('slm_k2', 'archview_claude35', 'claude_code_haiku', 'base_k2'):
    for _c, _cn in (('accuracyRating', 'accuracy'), ('detailRating', 'detail')):
        for _k in 'MPN':
            add(f'human.{_s}.{_cn}.{_k}', 'Table: human evaluation',
                {('slm_k2', 'accuracy'): ('5.3', '52.6', '42.1'), ('slm_k2', 'detail'): ('13.2', '52.6', '34.2'),
                 ('archview_claude35', 'accuracy'): ('10.5', '39.5', '50.0'),
                 ('archview_claude35', 'detail'): ('23.7', '39.5', '36.8'),
                 ('claude_code_haiku', 'accuracy'): ('10.5', '44.7', '44.7'),
                 ('claude_code_haiku', 'detail'): ('31.6', '23.7', '44.7'),
                 ('base_k2', 'accuracy'): ('0.0', '13.2', '86.8'), ('base_k2', 'detail'): ('2.6', '10.5', '86.8')
                 }[(_s, _cn)]['MPN'.index(_k)],
                lambda C, s=_s, c=_c, k=_k: H(C, s, c, k), f1)

# where each number stands in the paper of 2026-12-04 (after the failure table became Fig. 2)
TABLE = {'Table II': 'Fig. 3', 'Fig. 2': 'Fig. 3', 'Table III': 'Table II', 'Table IV': 'Fig. 2 (bar labels, shares)',
         'Table VII': 'Table III', 'Table VIII': 'Table IV', 'Table VIII caption': 'Table IV caption'}
for n, (nid, where, printed, fn, fmt) in enumerate(NUMBERS):
    if where.startswith(('Table', 'Fig')):
        w = TABLE.get(where, where)
    elif nid.startswith(('disc.', 'abstract.', 'intro.', 'conclusion.')):
        w = where
    elif nid.startswith(('rq1.', 'rq2.', 'judges.')) or nid.startswith('rq3.') and not nid.startswith(
            ('rq3.dense', 'rq3.ling_gpu', 'rq3.ling_compl', 'rq3.av_', 'rq3.compl', 'rq3.indexing', 'rq3.view_',
             'rq3.det_')):
        w = 'Sec. IV-A (RQ1)'
    elif nid.startswith('rq3.'):
        w = 'Sec. IV-B (RQ2)'
    else:
        w = where
    NUMBERS[n] = (nid, w, printed, fn, fmt)
