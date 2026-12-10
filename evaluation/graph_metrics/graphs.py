"""One graph form for every diagram we compare: references (reader graphs), our views (view.json) and ArchView's
Python diagram code. Follows the representation of R2ABench (arXiv 2604.06683): every node keeps a hierarchy path such as
"Backend::Auth Service"; entity nodes are the components that are scored, grouping nodes are pure containers (boundary,
layer, cluster, subnet); edges are directed and collapse when repeated; a double-headed arrow gives two directed edges;
plain lines are kept apart as undirected and are not compared; edge labels play no part.

items: (id, label, parent_id or None, is_grouping) ; edges: (from_id, to_id, direction, label), direction in
{'forward', 'both', 'none'}.
"""
from dataclasses import dataclass, field


@dataclass
class Graph:
    nodes: list = field(default_factory=list)            # every path: entities and grouping nodes
    entity_nodes: list = field(default_factory=list)     # scored components
    grouping_nodes: list = field(default_factory=list)   # containers
    edges: list = field(default_factory=list)            # unique directed (a, b) over nodes
    undirected_edges: list = field(default_factory=list)
    labels: dict = field(default_factory=dict)           # path -> label
    duplicate_edge_count: int = 0
    notes: list = field(default_factory=list)


def _clean(s):
    return ' '.join(str(s).replace('\\n', ' ').replace('\n', ' ').split())


def build(items, edges):
    """items/edges as described in the module docstring -> Graph with unique hierarchy paths."""
    by_id = {i[0]: i for i in items}
    path, used = {}, set()

    def label_of(i):  # '::' separates hierarchy levels: inside a name (C++ Foo::Bar) it becomes '.'
        return _clean(by_id[i][1]).replace('::', '.') or '[unnamed]'

    def make(i, seen=()):
        if i in path:
            return path[i]
        parent = by_id[i][2]
        base = label_of(i)
        prefix = make(parent, seen + (i,)) + '::' if parent in by_id and parent not in seen else ''
        p, n = prefix + base, 1
        while p in used:  # same label twice under one parent: keep both, numbered
            n += 1
            p = f'{prefix}{base} #{n}'
        used.add(p); path[i] = p
        return p

    for i in by_id:
        make(i)
    g = Graph()
    for i, lab, parent, grouping in items:
        g.nodes.append(path[i]); g.labels[path[i]] = label_of(i)
        (g.grouping_nodes if grouping else g.entity_nodes).append(path[i])
    seen, und = set(), set()
    for a, b, direction, _ in edges:
        if a not in path or b not in path:
            g.notes.append(f'edge with unknown endpoint dropped: {a} {b}')
            continue
        pa, pb = path[a], path[b]
        if direction == 'none':
            und.add(tuple(sorted((pa, pb)))); continue
        for e in ([(pa, pb)] if direction == 'forward' else [(pa, pb), (pb, pa)]):
            if e in seen:
                g.duplicate_edge_count += 1
            seen.add(e)
    g.edges = sorted(seen)
    g.undirected_edges = sorted(und)
    return g


def from_reference(ref):
    """Reader graph (BRIEF.md): nodes with a group id, groups with a parent id."""
    items = [(n['id'], n['label'], n.get('group'), False) for n in ref['nodes']] + \
            [(x['id'], x['label'], x.get('parent'), True) for x in ref['groups']]
    return build(items, [(e['from'], e['to'], e['direction'], e.get('label', '')) for e in ref['edges']])


def from_view(view):
    """Our view.json: elements (group flag, parent number) and drawn arrows (relations and scenario steps)."""
    items = [(e['n'], e['name'], e.get('parent') or None, bool(e.get('group'))) for e in view['elements']]
    edges, seen = [], set()
    for r in view['relations']:
        edges.append((r['from'], r['to'], 'both' if r.get('both') else 'forward', r.get('label', '')))
        seen.add((r['from'], r['to']))
    for s in view.get('steps') or []:
        if (s['from'], s['to']) not in seen:  # a step against a relation's direction is drawn too: kept
            edges.append((s['from'], s['to'], 'forward', s.get('label', '')))
    return build(items, edges)
