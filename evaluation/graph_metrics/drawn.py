"""The graph of a drawn diagram, read from the code that drew it: the same reading for ViewSmith and the baseline.

Both systems draw with code. ViewSmith writes mingrammer `diagrams` Python (view.py) or, for a UML notation,
PlantUML (view.puml); the baseline writes `diagrams` Python (attempt_N.py). The Python is run with Graphviz rendering
intercepted, and the DOT it would have rendered is read with `dot -Tjson`. PlantUML is read from its text: a sequence
diagram by a small reader of its participants and messages, any other (component, class) by R2ABench's own parser
(external/r2abench, evaluation_script/plantuml_parser.py), whose rules then apply (package, folder and frame are groups;
a declared composite component stays a component). What is scored is what was drawn, not a system's intermediate
model: ViewSmith's view.json differs from its picture (the renderer drops empty groups, flattens a view that is not
nested, draws arrows without heads when the spec's connectors have no direction).

Reading rules (R2ABench's graph form, graphs.py): a Graphviz cluster is a grouping node (a legend cluster is left
out); every other visible node is a component, named by its label, or by its icon when it has no label; an arrow is
directed, two-way only when both heads are drawn (dir=both, neither head set to none), and a line without a head
(dir=none, or its only head set to none) is kept apart as undirected;
an arrow clipped at a cluster's border (lhead/ltail) ends at that cluster; invisible nodes and edges are left out.
The baseline's `plantuml` library is intercepted the same way (no request to plantuml.com) and its text read as above.

parse(path, image=None) -> (Graph, info); raises DrawnError when no graph can be read. `image` (the file a baseline
run wrote) picks the diagram when a script draws several.
"""
import html
import json
import os
import re
import subprocess
import sys
import tempfile

from .graphs import Graph, build

DEFAULT_PY = os.path.expanduser('~/research/CodeToDiagram/venv/bin/python3')


class DrawnError(Exception):
    pass


def diagrams_python():
    """A Python where `diagrams` imports (ARCHVIEW_DIAGRAMS_PYTHON, else CodeToDiagram's venv); never a silent fallback,
    which once turned every baseline into 'could not read'."""
    py = os.environ.get('ARCHVIEW_DIAGRAMS_PYTHON') or (DEFAULT_PY if os.path.exists(DEFAULT_PY) else sys.executable)
    if subprocess.run([py, '-I', '-c', 'import diagrams'], capture_output=True).returncode != 0:
        raise RuntimeError(f'no `diagrams` library in {py}: set ARCHVIEW_DIAGRAMS_PYTHON')
    return py


HARNESS = r'''
import json, os, sys
import graphviz
captured = []
def render(self, *a, **kw):
    captured.append({"filename": str(getattr(self, "filename", "") or ""), "format": str(getattr(self, "format", "") or ""),
                     "source": self.source})
    return ""
_remove = os.remove
def remove(path, *a, **kw):  # diagrams deletes the .dot file render() would have written; nothing was written
    try:
        _remove(path, *a, **kw)
    except FileNotFoundError:
        pass
os.remove = remove
for cls in (graphviz.Digraph, graphviz.Graph):
    cls.render = render
    cls.view = lambda self, *a, **kw: ""
    cls.pipe = lambda self, *a, **kw: (captured.append({"filename": "", "format": "", "source": self.source}) or b"")
pumls = []
try:  # the baseline's `plantuml` library (UML specs): the text is captured, nothing is sent to plantuml.com
    import plantuml
    def processes(self, text):
        pumls.append({"filename": "", "source": text})
        return b""
    def processes_file(self, filename, outfile=None, errorfile=None, directory=""):
        pumls.append({"filename": str(outfile or os.path.splitext(filename)[0] + ".png"),
                      "source": open(filename, encoding="utf-8", errors="ignore").read()})
        return True
    plantuml.PlantUML.processes = processes
    plantuml.PlantUML.processes_file = processes_file
    plantuml.PlantUML.get_url = lambda self, text: "http://localhost/"
except ImportError:
    pass
target = sys.argv[1]
sys.argv = [target]
error = None
try:
    exec(compile(open(target, encoding="utf-8", errors="ignore").read(), target, "exec"), {"__name__": "__main__", "__file__": target})
except BaseException as e:
    error = f"{type(e).__name__}: {e}"[:300]
sys.stdout.write("\n===DRAWN===\n" + json.dumps({"dots": captured, "pumls": pumls, "error": error}))
'''


HTML_TAG = re.compile(r'</?(?:b|i|u|s|o|br|font|table|tr|td|th|sub|sup|img|hr|vr|html)\b[^>]*/?>', re.I)


def invisible(o):
    """Graphviz hides an object whose style holds invis or invisible (style="filled,invis" too)."""
    return any(t.strip().lower() in ('invis', 'invisible') for t in str(o.get('style', '')).split(','))


def clean(s):
    s = '' if s is None else str(s)
    if s.startswith('<') and s.endswith('>') and re.search(HTML_TAG, s[1:-1]):  # a whole HTML label
        s = s[1:-1]
    s = re.sub(r'<br\b[^>]*>', ' ', s, flags=re.I)  # a line break is a space; other tags join their text
    s = html.unescape(re.sub(HTML_TAG, '', s))  # HTML tags anywhere (dot -Tjson drops the outer <>); <<service>> stays
    s = s.replace('\\n', ' ').replace('\\l', ' ').replace('\\r', ' ')
    return ' '.join(s.split())


def is_legend(o):
    return 'legend' in str(o.get('name', '')).lower() or clean(o.get('label', '')).lower() == 'legend'


def dot_to_graph(dot):
    """Graph of one DOT source (via `dot -Tjson`)."""
    r = subprocess.run(['dot', '-Tjson'], input=dot, capture_output=True, text=True, timeout=120)
    if r.returncode != 0 or not r.stdout.strip():
        raise DrawnError(f'dot could not read the graph: {r.stderr.strip()[:200]}')
    g = json.loads(r.stdout)
    objs = g.get('objects', [])
    n_sub = g.get('_subgraph_cnt', 0)  # dot -Tjson lists the subgraphs first, then the nodes
    subgraphs, nodes = objs[:n_sub], objs[n_sub:]
    clusters = {o['_gvid']: o for o in subgraphs if str(o.get('name', '')).lower().startswith('cluster')
                or str(o.get('cluster', '')).lower() == 'true'}  # rank=same subgraphs are not groups
    legend = {c for c, o in clusters.items() if is_legend(o)}
    legend_nodes = {n for c in legend for n in clusters[c].get('nodes', [])}
    clusters = {c: o for c, o in clusters.items() if c not in legend}
    size = {c: len(o.get('nodes', [])) for c, o in clusters.items()}
    parent_of_cluster = {}
    for c, o in clusters.items():
        enclosing = [p for p, q in clusters.items() if p != c and c in q.get('subgraphs', [])]
        parent_of_cluster[c] = min(enclosing, key=lambda p: size[p]) if enclosing else None
    node_cluster = {}
    for c in sorted(clusters, key=lambda c: -size[c]):  # outermost first, so the innermost cluster wins
        for n in clusters[c].get('nodes', []):
            node_cluster[n] = c
    items, ids = [], {}
    for c, o in clusters.items():
        ids[o['name']] = f'g{c}'
        items.append((f'g{c}', clean(o.get('label', '')) or re.sub(r'^cluster_?', '', o['name'], flags=re.I),
                      f'g{parent_of_cluster[c]}' if parent_of_cluster[c] is not None else None, True))
    for o in nodes:
        v = o['_gvid']
        if v in legend_nodes or invisible(o):
            continue
        raw = str(o.get('label', '\\N'))
        label = clean(raw.replace('\\N', str(o.get('name', ''))))  # \N: the node's own name (plain graphviz)
        if not label:
            label = clean(os.path.splitext(os.path.basename(str(o.get('image', ''))))[0]) or clean(o.get('xlabel')) \
                or '[unnamed]'
        items.append((f'n{v}', label, f'g{node_cluster[v]}' if v in node_cluster else None, False))
    known = {i[0] for i in items}
    edges = []
    for e in g.get('edges', []):
        if invisible(e):
            continue
        a, b = f'n{e["tail"]}', f'n{e["head"]}'
        if e.get('ltail') in ids:
            a = ids[e['ltail']]
        if e.get('lhead') in ids:
            b = ids[e['lhead']]
        if a not in known or b not in known:  # an end in the legend
            continue
        d = str(e.get('dir', 'forward' if g.get('directed', True) else 'none')).lower()
        head = str(e.get('arrowhead', 'normal')).lower() != 'none'
        tail = str(e.get('arrowtail', 'normal')).lower() != 'none'
        if d == 'both':  # a head with arrowhead/arrowtail=none is not drawn
            d = 'both' if head and tail else 'forward' if head else 'back' if tail else 'none'
        elif d == 'forward' and not head or d == 'back' and not tail:
            d = 'none'
        if d == 'back':
            a, b, d = b, a, 'forward'
        edges.append((a, b, {'forward': 'forward', 'both': 'both', 'none': 'none'}.get(d, 'forward'),
                      clean(e.get('label') or e.get('xlabel'))))
    return build(items, edges)


def parse_python(path, image=None):
    with tempfile.TemporaryDirectory() as tmp:
        h = os.path.join(tmp, 'harness.py')
        open(h, 'w').write(HARNESS)
        r = subprocess.run([diagrams_python(), '-I', h, os.path.abspath(path)], cwd=tmp, capture_output=True,
                           text=True, timeout=300)
    if '===DRAWN===' not in r.stdout:
        raise DrawnError(f'the script did not finish: {r.stderr.strip()[-300:]}')
    out = json.loads(r.stdout.split('===DRAWN===\n', 1)[1])
    dots = [d for d in out['dots'] if d['source'].strip()]
    pumls = [d for d in out.get('pumls', []) if d['source'].strip()]
    drawn = dots or pumls
    if not drawn:
        raise DrawnError(f'no diagram drawn ({out["error"] or "no render call"})')
    pick = drawn[0]
    if image and len(drawn) > 1:  # the diagram whose file the run kept
        stem = os.path.splitext(os.path.basename(image))[0]
        named = [d for d in drawn if os.path.splitext(os.path.basename(d['filename']))[0] == stem
                 or os.path.basename(d['filename']).startswith(stem)]
        pick = named[0] if named else pick
    if dots:
        return dot_to_graph(pick['source']), {'diagrams_drawn': len(drawn)}
    g, info = parse_plantuml_text(pick['source'])
    return g, dict(info, diagrams_drawn=len(drawn), via='plantuml library')


R2A_SCRIPTS = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),
                           'external', 'r2abench', 'extracted', 'R2ABench', 'evaluation_script')
SEQ_DECL = re.compile(r'^\s*(participant|actor|boundary|control|entity|database|collections|queue)\s+'
                      r'("([^"]*)"|(?![-<.])[\w.$-]+)(?:\s+as\s+([\w.$-]+))?(?!\S)', re.I)  # not a message line such as 'Queue -> X'
SEQ_MSG = re.compile(r'^\s*([\w.$-]+|"[^"]+")\s*(<?-+>{1,2}|<{1,2}-+>?|<?\.+>{1,2}|-+[x\\/]|<-+)\s*([\w.$-]+|"[^"]+")\s*(?::\s*(.*))?$')


def _strip_global(p):
    return p[len('Global::'):] if p.startswith('Global::') else p


def parse_sequence(src):
    """A PlantUML sequence diagram: participants are components (inside a box: its group), messages directed edges."""
    items, alias, box, boxes = [], {}, None, 0
    for line in src.splitlines():
        t = line.strip()
        m = re.match(r'^box\b\s*("([^"]*)"|[^#]*)?', t, re.I)
        if m and not t.lower().startswith('box end'):
            boxes += 1
            box = f'box{boxes}'
            items.append((box, clean((m.group(2) or m.group(1) or '').strip()) or f'box {boxes}', None, True))
            continue
        if re.match(r'^end\s*box', t, re.I):
            box = None
            continue
        m = SEQ_DECL.match(t)
        if m:
            label = m.group(3) if m.group(3) is not None else m.group(2)
            a = m.group(4) or m.group(2).strip('"')
            alias[a] = a
            items.append((a, clean(label), box, False))
    edges = []
    for line in src.splitlines():
        m = SEQ_MSG.match(line)
        if not m:
            continue
        a, arrow, b = m.group(1).strip('"'), m.group(2), m.group(3).strip('"')
        for x in (a, b):
            if x not in alias:  # a participant used without a declaration
                alias[x] = x
                items.append((x, x, None, False))
        if arrow.startswith('<') and arrow.endswith('>'):
            edges.append((a, b, 'both', clean(m.group(4))))
        elif arrow.startswith('<'):
            edges.append((b, a, 'forward', clean(m.group(4))))
        else:
            edges.append((a, b, 'forward', clean(m.group(4))))
    return build(items, edges)


def parse_plantuml(path):
    return parse_plantuml_text(open(path, encoding='utf-8', errors='ignore').read())


def parse_plantuml_text(src):
    """A sequence diagram with parse_sequence; any other PlantUML (component, class) with R2ABench's own parser."""
    m = re.search(r'@startuml.*?@enduml', src, re.S | re.I)
    src = m.group(0) if m else src
    if re.search(r'^\s*(participant\s|autonumber\b)', src, re.M | re.I):
        return parse_sequence(src), {'diagrams_drawn': 1, 'plantuml': 'sequence'}
    sys.path.insert(0, R2A_SCRIPTS)
    try:
        from plantuml_parser import PlantUMLParser
    finally:
        sys.path.remove(R2A_SCRIPTS)
    d = PlantUMLParser().parse(src)
    if d.parse_errors:
        raise DrawnError(f'R2ABench\'s PlantUML parser: {d.parse_errors[:3]}')
    ent = [_strip_global(n) for n in d.entity_nodes]
    grp = [_strip_global(n) for n in d.grouping_nodes]
    g = Graph(nodes=ent + grp, entity_nodes=ent, grouping_nodes=grp,
              edges=sorted({(_strip_global(a), _strip_global(b)) for a, b in d.edges}),
              undirected_edges=sorted({tuple(sorted((_strip_global(a), _strip_global(b)))) for a, b in d.undirected_edges}),
              labels={n: n.split('::')[-1] for n in ent + grp}, duplicate_edge_count=d.duplicate_edge_count)
    return g, {'diagrams_drawn': 1, 'plantuml': 'R2ABench parser'}


def parse(path, image=None):
    if not path or not os.path.exists(path):
        raise DrawnError(f'no drawing code: {path}')
    g, info = parse_plantuml(path) if path.endswith(('.puml', '.plantuml')) else parse_python(path, image)
    if not g.entity_nodes:
        raise DrawnError('the drawn diagram has no components')
    return g, info
