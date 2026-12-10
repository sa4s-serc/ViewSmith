"""Converts a reader's reference graph (BRIEF.md) into the view-model format of viewsmith (view.json), so the
renderer can redraw it and the same code can score our views, ArchView's views and the references alike.

Usage: python reference_to_view.py <graph.json> <view.json> [<spec.json>]
       (writes the view and, if given, a neutral spec for rendering: boxes and arrows, nested, labelled)
"""
import json
import sys

KINDS = {'actor', 'client', 'server', 'database', 'queue', 'external_service', 'service', 'subsystem', 'package',
         'class', 'function', 'technology', 'deployment_resource', 'device'}  # BRIEF.md names devices as components


def validate(g):
    """Returns a list of problems (empty when the graph is well formed)."""
    errs = []
    nids = [n['id'] for n in g.get('nodes', [])]
    gids = [x['id'] for x in g.get('groups', [])]
    ids = nids + gids
    if len(set(ids)) != len(ids):
        errs.append('duplicate ids')
    for n in g.get('nodes', []):
        if n.get('group') not in (None, *gids):
            errs.append(f'node {n["id"]}: unknown group {n.get("group")}')
        if n.get('kind') not in KINDS:
            errs.append(f'node {n["id"]}: kind {n.get("kind")!r}')
    for x in g.get('groups', []):
        if x.get('parent') not in (None, *gids):
            errs.append(f'group {x["id"]}: unknown parent {x.get("parent")}')
    for e in g.get('edges', []):
        for end in ('from', 'to'):
            if e.get(end) not in ids:
                errs.append(f'edge {e.get("from")}->{e.get("to")}: unknown {end}')
        if e.get('direction') not in ('forward', 'both', 'none'):
            errs.append(f'edge {e.get("from")}->{e.get("to")}: direction {e.get("direction")!r}')
    # containment cycles
    par = {x['id']: x.get('parent') for x in g.get('groups', [])}
    for gid in par:
        seen, p = {gid}, par[gid]
        while p:
            if p in seen:
                errs.append(f'group cycle at {gid}'); break
            seen.add(p); p = par.get(p)
    return errs


def to_view(g):
    index = {}
    els = []
    for n in g['nodes']:
        index[n['id']] = len(els) + 1
        els.append({'n': len(els) + 1, 'key': n['id'], 'name': n['label'], 'kind': n['kind'], 'parent': 0,
                    'files': [], 'aliases': [], 'defined': True})
    for x in g['groups']:
        index[x['id']] = len(els) + 1
        els.append({'n': len(els) + 1, 'key': x['id'], 'name': x['label'], 'kind': 'subsystem', 'parent': 0,
                    'files': [], 'aliases': [], 'defined': True, 'group': True})
    for n in g['nodes']:
        if n.get('group'):
            els[index[n['id']] - 1]['parent'] = index[n['group']]
    for x in g['groups']:
        if x.get('parent'):
            els[index[x['id']] - 1]['parent'] = index[x['parent']]
    rels, steps = [], []
    for e in g['edges']:
        a, b = index[e['from']], index[e['to']]
        rels.append({'from': a, 'to': b, 'kind': 'uses', 'label': e.get('label') or '', 'basis': 'reference',
                     'code_link': False, **({'both': True} if e.get('direction') == 'both' else {})})
        if isinstance(e.get('step'), int):
            steps.append((e['step'], {'from': a, 'to': b, 'label': e.get('label') or ''}))
    steps = [s for _, s in sorted(steps, key=lambda t: t[0])]
    return {'dynamic': bool(steps), 'elements': els, 'relations': rels, 'steps': steps}


NEUTRAL_SPEC = {'Architectural Notation': 'boxes_and_arrows', 'Colored?': 'y', 'Legend?': 'n', 'Nested Components?': 'y',
                'Explicit Connectors?': 'n', 'Connectors Direction': 'uni', 'Explicit Ports/Interfaces?': 'n',
                'Behavior': 'static', 'Granularity': 'medium', 'Shapes': 'rectangles'}

if __name__ == '__main__':
    g = json.load(open(sys.argv[1]))
    problems = validate(g)
    if problems:
        print('PROBLEMS:', *problems, sep='\n  ')
        sys.exit(1)
    json.dump(to_view(g), open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
    if len(sys.argv) > 3:
        json.dump(NEUTRAL_SPEC, open(sys.argv[3], 'w'), indent=1)
    print('ok:', len(g['nodes']), 'nodes,', len(g['groups']), 'groups,', len(g['edges']), 'edges')
