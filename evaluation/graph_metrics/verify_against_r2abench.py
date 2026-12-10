"""Checks our port of the L1 metrics (l1.py) against R2ABench's saved results, without their PlantUML parser.

For each output of their release that passed L0, the graphs are rebuilt from files in the release: the component sets
from the two complete scans of the cached alignment (judge_alignment_v2_*.json), the comparable edges from
Results/edge_audits/<id>.json; container nodes are the other edge endpoints. Our evaluate() is then run and compared with
the saved row of Results/l1.csv (hierarchy-aware protocol).

Usage: python verify_against_r2abench.py <R2ABench_dir>
"""
import csv, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from graph_metrics.graphs import Graph
from graph_metrics.l1 import evaluate

R = sys.argv[1]
rows = {r['id']: r for r in csv.DictReader(open(f'{R}/Results/l1.csv'))}
man = {r['id']: r for r in csv.DictReader(open(f'{R}/Results/manifest.csv'))}
PAIRS = [('node_coverage', 'l1_node_coverage'), ('gen_precision', 'l1_gen_precision'), ('edge_precision', 'l1_edge_precision'),
         ('edge_recall', 'l1_edge_recall'), ('edge_f1', 'l1_edge_f1'), ('boundary_accuracy', 'l1_boundary_accuracy'),
         ('structural_similarity', 'l1_structural_similarity'), ('matched_groups', 'l1_matched_group_count'),
         ('god_ratio', 'l1_god_ratio')]
ok = {k: 0 for k, _ in PAIRS}; n = 0; bad = []; skipped = 0; god_skipped = 0
for i, row in rows.items():
    m = man.get(i)
    if not m or row.get('l1_status') != 'completed' or not m.get('alignment_path') or not os.path.exists(f'{R}/{m["alignment_path"]}') \
            or not os.path.exists(f'{R}/Results/edge_audits/{i}.json'):
        skipped += 1; continue
    al = json.load(open(f'{R}/{m["alignment_path"]}'))
    au = json.load(open(f'{R}/Results/edge_audits/{i}.json'))
    ref_e = [i2['gt_node'] for i2 in al['reference_node_coverage']]
    pred_e = [i2['predicted_node'] for i2 in al['predicted_node_grounding']]
    re_, pe_ = [tuple(e) for e in au['reference_edges']], [tuple(e) for e in au['predicted_edges']]
    def graph(ent, edges):
        ends = {x for e in edges for x in e}
        nodes = list(ent) + sorted(ends - set(ent))
        return Graph(nodes=nodes, entity_nodes=list(ent), grouping_nodes=[x for x in nodes if x not in set(ent)], edges=edges)
    try:
        mine, _ = evaluate(graph(ref_e, re_), graph(pred_e, pe_), al)
    except Exception as ex:
        bad.append((i, f'{type(ex).__name__}: {ex}'[:100])); continue
    n += 1
    for k, col in PAIRS:
        if k == 'god_ratio' and row.get('l1_excluded_internal_predicted_edge_count') not in ('0', '', None):
            god_skipped += 1  # the audit leaves out internal split/merge edges, which god_ratio counts
            continue
        a, b = mine[k], row.get(col)
        b = float(b) if b not in (None, '') else None
        same = (a is None and b is None) or (a is not None and b is not None and abs(a - b) < 2e-5 * (100 if k == 'structural_similarity' else 1) + 1e-9)
        ok[k] += same
        if not same and len(bad) < 12:
            bad.append((i, k, a, b))
print(f'compared {n} outputs (skipped {skipped} without alignment/audit)')
for k, _ in PAIRS:
    m = n - god_skipped if k == 'god_ratio' else n
    print(f'  {k:22s} identical on {ok[k]} of {m}' + (' checkable (the audits leave out internal split/merge edges)'
                                                      if k == 'god_ratio' else ''))
print('first differences:', bad[:12])
