"""Structural comparison of a generated view with a reference view, after a semantic alignment.

The definitions are those of R2ABench's L1 (Li et al., arXiv 2604.06683; evaluation_script/L1_V2.md and
L1_HIERARCHY_OFFLINE.md of its data release), written here for our Graph form (graphs.py):

  node_coverage      share of reference components that the generated components, singly or jointly, cover
                     (from a complete reference-side scan)
  gen_precision      share of generated components that correspond to a reference concept
                     (from a complete generated-side scan; a component absent from the reference is not "wrong")
  edge precision/recall/F1   directed edges; a generated edge is supported, and a reference edge recovered, when its
                     two ends share an aligned group with the two ends of an edge on the other side. An end that is
                     a container reaches the groups of its descendants. No reachability, no labels, no one-to-one
                     restriction across sides. Edges between members of one split/merge group are excluded.
  boundary_accuracy  share of matched groups placed in a consistent layer or boundary
  structural_similarity  100 * (1 - D / Z): D = unmatched reference components + unmatched generated components
                     + unmatched reference edges + unmatched generated edges + inconsistent groups;
                     Z = components of both sides + comparable edges of both sides + matched groups; unit weights.
                     It is not an optimised graph edit distance.
  god_ratio          share of generated components whose degree is above mean + 2 SD and above 2 (actual incidence
                     of every directed edge, container links included; the release's l1_hierarchy.py). R2ABench's
                     release dropped orphan ratio and GED accuracy (L1_V2.md); so do we.

A zero denominator gives None (never a perfect score). Edge F1 is None when both edge sets are empty, 0 when exactly
one is empty.

Alignment (what a judge returns, with node paths as names):
  reference_node_coverage  [{gt_node, covered, covering_predicted_nodes}]   one entry per reference component
  predicted_node_grounding [{predicted_node, grounded, reference_nodes}]    one entry per generated component
  matched_pairs            [{gt_nodes, predicted_nodes, is_boundary_correct}]  disjoint 1:1, 1:N or N:1 groups
"""
import copy


def normalize_alignment(raw, ref_ids, pred_ids):
    """A judge answers with node ids (r1.., p1..) in R2ABench's two shapes; returns the form above with node paths.
    ref_ids / pred_ids: {id: path}."""
    def r(i):
        return ref_ids.get(i, i)

    def p(i):
        return pred_ids.get(i, i)
    out = {'reference_node_coverage': [], 'predicted_node_grounding': [], 'matched_pairs': []}
    for x in raw.get('reference_node_coverage', []):
        out['reference_node_coverage'].append({'gt_node': r(x['gt_node']), 'covered': x['covered'],
                                               'covering_predicted_nodes': [p(i) for i in x.get('covering_predicted_nodes', [])]})
    for x in raw.get('predicted_node_grounding', []):
        out['predicted_node_grounding'].append({'predicted_node': p(x['predicted_node']), 'grounded': x['grounded'],
                                                'reference_nodes': [r(i) for i in x.get('reference_nodes', [])]})
    for g in raw.get('matched_pairs', []):
        if 'gt_nodes' in g:      # merge: several reference nodes, one generated anchor
            gt = [r(i) for i in g['gt_nodes']]
            pr = [p(g['predicted_node'])] if 'predicted_node' in g else [p(i) for i in g.get('predicted_nodes', [])]
        else:                    # one-to-one or split: one reference anchor
            gt = [r(g['gt_node'])]
            pr = [p(i) for i in g.get('predicted_nodes', [])]
        out['matched_pairs'].append({'gt_nodes': gt, 'predicted_nodes': pr,
                                     'is_boundary_correct': g['is_boundary_correct']})
    return out


def validate_alignment(data, reference_nodes, predicted_nodes):
    """Both scans must cover every component exactly once, positive judgments need support, groups are disjoint 1:1, 1:N
    or N:1. Never fills in a missing judgment from group membership."""
    data = copy.deepcopy(data)
    r, p = set(reference_nodes), set(predicted_nodes)
    for field, key, flag, support, expected, opposite in (
            ('reference_node_coverage', 'gt_node', 'covered', 'covering_predicted_nodes', r, p),
            ('predicted_node_grounding', 'predicted_node', 'grounded', 'reference_nodes', p, r)):
        scan, seen = data.get(field), set()
        if not isinstance(scan, list):
            raise ValueError(f'{field}: complete scan required')
        for it in scan:
            name = it.get(key)
            if name not in expected or name in seen:
                raise ValueError(f'{field}: unknown or duplicate node {name!r}')
            seen.add(name)
            if type(it.get(flag)) is not bool:
                raise ValueError(f'{field}: {flag} must be boolean')
            refs = it.get(support)
            if not isinstance(refs, list) or any(n not in opposite for n in refs) or len(set(refs)) != len(refs):
                raise ValueError(f'{field}: invalid supporting nodes for {name!r}')
            if it[flag] and not refs:
                raise ValueError(f'{field}: positive judgment without support for {name!r}')
        if seen != expected:
            raise ValueError(f'{field}: missing nodes {sorted(expected - seen)!r}')
    used_r, used_p = set(), set()
    for g in data.get('matched_pairs', []):
        a, b = g.get('gt_nodes'), g.get('predicted_nodes')
        if not a or not b or any(n not in r for n in a) or any(n not in p for n in b):
            raise ValueError('matched group needs nonempty known nodes on both sides')
        if len(set(a)) != len(a) or len(set(b)) != len(b):
            raise ValueError('duplicate node inside a matched group')
        if len(a) > 1 and len(b) > 1:
            raise ValueError('many-to-many group not supported')
        if used_r & set(a) or used_p & set(b):
            raise ValueError('overlapping matched groups')
        if type(g.get('is_boundary_correct')) is not bool:
            raise ValueError('boundary judgment must be boolean')
        used_r |= set(a); used_p |= set(b)
        g['match_type'] = '1:1' if len(a) == len(b) == 1 else ('1:N' if len(a) == 1 else 'N:1')
    data['unmatched_gt_nodes'] = sorted(r - used_r)
    data['unmatched_predicted_nodes'] = sorted(p - used_p)
    return data


def _ratio(n, d):
    return n / d if d else None


def _path(node):
    """Path segments of a node; a leading 'Global' is R2ABench's synthetic top-level prefix, not a node."""
    parts = tuple(node.split('::'))
    return parts[1:] if parts[0] == 'Global' and len(parts) > 1 else parts


def _base_edges(data, gt_edges, pred_edges):
    """Comparable edges, excluding edges between distinct members of one accepted split/merge group."""
    r_group, p_group, split_merge = {}, {}, set()
    for i, g in enumerate(data['matched_pairs']):
        r_group.update((n, i) for n in g['gt_nodes'])
        p_group.update((n, i) for n in g['predicted_nodes'])
        if len(g['gt_nodes']) > 1 or len(g['predicted_nodes']) > 1:
            split_merge.add(i)

    def partition(edges, mapping):
        internal, comparable = set(), set()
        for a, b in set(edges):
            if a != b and a in mapping and b in mapping and mapping[a] == mapping[b] and mapping[a] in split_merge:
                internal.add((a, b))
            else:
                comparable.add((a, b))
        return sorted(comparable), sorted(internal)
    return partition(gt_edges, r_group), partition(pred_edges, p_group)


def _anchors(graph, data, side):
    """Matched groups with a member at or below each graph node (a container reaches its descendants' groups)."""
    field = 'gt_nodes' if side == 'reference' else 'predicted_nodes'
    members = [(i, _path(n)) for i, g in enumerate(data['matched_pairs']) for n in g[field]]
    return {node: frozenset(i for i, m in members if m[:len(_path(node))] == _path(node)) for node in graph.nodes}


def hierarchical_edges(gt, pred, data):
    (r, ri), (p, pi) = _base_edges(data, gt.edges, pred.edges)
    ra, pa = _anchors(gt, data, 'reference'), _anchors(pred, data, 'predicted')

    def keys(edges, anchors):
        return [{(x, y) for x in anchors[a] for y in anchors[b]} for a, b in edges]
    rk, pk = keys(r, ra), keys(p, pa)
    r_all, p_all = set().union(*rk) if rk else set(), set().union(*pk) if pk else set()
    covered = [e for e, k in zip(r, rk) if k & p_all]
    supported = [e for e, k in zip(p, pk) if k & r_all]
    prec, rec = _ratio(len(supported), len(p)), _ratio(len(covered), len(r))
    f1 = None if not p and not r else (2 * prec * rec / (prec + rec) if prec and rec else 0.0)
    return dict(precision=prec, recall=rec, f1=f1, reference_edges=r, predicted_edges=p,
                covered_reference_edges=covered, supported_predicted_edges=supported,
                unmatched_reference_edges=[e for e in r if e not in covered],
                unmatched_predicted_edges=[e for e in p if e not in supported],
                internal_reference_edges=ri, internal_predicted_edges=pi,
                reference_unanchored=[e for e in r if not ra[e[0]] or not ra[e[1]]],
                predicted_unanchored=[e for e in p if not pa[e[0]] or not pa[e[1]]])


def evaluate(gt, pred, alignment):
    """Metrics of the generated graph `pred` against the reference graph `gt` for one alignment."""
    data = validate_alignment(alignment, gt.entity_nodes, pred.entity_nodes)
    e = hierarchical_edges(gt, pred, data)
    groups = data['matched_pairs']
    m = len(groups)
    b = sum(not g['is_boundary_correct'] for g in groups)
    nr, np_ = len(data['unmatched_gt_nodes']), len(data['unmatched_predicted_nodes'])
    er, ep = len(e['unmatched_reference_edges']), len(e['unmatched_predicted_edges'])
    d = nr + np_ + er + ep + b
    z = len(gt.entity_nodes) + len(pred.entity_nodes) + len(e['reference_edges']) + len(e['predicted_edges']) + m
    degree = dict.fromkeys(pred.entity_nodes, 0)
    for a, c in pred.edges:
        for n in (a, c):
            if n in degree:
                degree[n] += 1
    deg = list(degree.values())
    mean = sum(deg) / len(deg) if deg else 0
    sd = (sum((v - mean) ** 2 for v in deg) / len(deg)) ** 0.5 if deg else 0
    god = sum(v > mean + 2 * sd and v > 2 for v in deg) / len(deg) if deg else None
    return {
        'reference_nodes': len(gt.entity_nodes), 'generated_nodes': len(pred.entity_nodes),
        'reference_edges': len(e['reference_edges']), 'generated_edges': len(e['predicted_edges']),
        'node_coverage': _ratio(sum(i['covered'] for i in data['reference_node_coverage']), len(gt.entity_nodes)),
        'gen_precision': _ratio(sum(i['grounded'] for i in data['predicted_node_grounding']), len(pred.entity_nodes)),
        'edge_precision': e['precision'], 'edge_recall': e['recall'], 'edge_f1': e['f1'],
        'boundary_accuracy': _ratio(m - b, m), 'matched_groups': m,
        'structural_similarity': 100 * (1 - d / z) if z else None,
        'god_ratio': god,
        'unanchored_reference_edges': len(e['reference_unanchored']), 'unanchored_generated_edges': len(e['predicted_unanchored']),
    }, e
