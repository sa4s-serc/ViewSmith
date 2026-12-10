"""Renderer for informal notations (icons_and_arrows, boxes_and_arrows, boxes): view model -> mingrammer `diagrams`
Python -> PNG. No model. This is the notation ArchView itself renders with, but the SLM never writes the code:
the view model is compiled here, and every icon class comes from the closed list of the installed library
(rendering/icon_index.json, built by rendering/build_icon_index.py), so a class name cannot be invented.

Icon choice per element (first that applies):
1. icons notation only: a technology icon whose class name matches one of the element's names (exact after
   normalisation, then a vendor-stripped name, then a 4+ character word of the name), preferring the cloud
   provider the view's other elements name (AWS / Azure / GCP / OCI / IBM ...), then on-prem, SaaS and
   programming icons.
2. icons notation: a generic icon only for kinds where it claims nothing false (KIND_ICON: user, client, server,
   internet cloud for external services, and since v1.1 change K2 a generic database and queue icon, so an icon
   view does not mix logos with plain store boxes). Resources and unknown technologies get no product-looking
   icon: they are boxes.
3. otherwise a labelled box, filled with a fixed colour per kind (KIND_FILL; neutral when Colored? = n).

Presentation-only normalisation (normalise(), each change logged to <out>.render.json): a group whose only member
is named like it (a box around a box) is replaced by that member; empty groups are dropped.

Edges: curved splines (the library's default, orthogonal routing, cannot place labels on edges, so they floated); edges to a group stop at its border (compound, lhead/ltail); dynamic steps are numbered per connected
flow (1, 2, 3 for one flow; A1, A2, B1 when the steps form several flows).

Legend? = y: one table listing each symbol and arrow style actually drawn.

Layout: a fixed list of variants (VARIANTS: direction x routing x spacing) is laid out by Graphviz and scored by
layout_lint.py (crossings, edges through nodes, detached labels, overlaps, aspect); the lowest penalty is drawn, and
any label still detached is joined to its edge with a leader line (Graphviz decorate). No model is involved.

Usage: python icons.py <view.json> <spec.json> <out_basename>   (writes .py and .png)
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # run as a script
from viewsmith.spec_fields import connectors  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
# Python that has the `diagrams` library installed (default: the current interpreter)
VENV_PY = os.environ.get('ARCHVIEW_DIAGRAMS_PYTHON', sys.executable)
INDEX = json.load(open(os.path.join(HERE, 'icon_index.json')))

VENDOR = r'^(amazon|aws|azure|microsoft|google|gcp|googlecloud|oracle|oci|ibm|apache|alibaba|alibabacloud)'
PROVIDER_HINT = {'aws': r'\b(aws|amazon)\b', 'azure': r'\b(azure|microsoft)\b', 'gcp': r'\b(gcp|google cloud|bigquery)\b',
                 'oci': r'\b(oci|oracle cloud)\b', 'ibm': r'\bibm\b', 'alibabacloud': r'\balibaba\b',
                 'digitalocean': r'\bdigitalocean\b', 'k8s': r'\b(kubernetes|k8s)\b'}
BASE_ORDER = ['onprem', 'saas', 'programming', 'elastic', 'firebase', 'k8s', 'generic', 'gis']
FALLBACK = {
    'actor': ('diagrams.onprem.client', 'User'), 'client': ('diagrams.onprem.client', 'Client'),
    'database': ('diagrams.generic.database', 'SQL'), 'queue': ('diagrams.programming.flowchart', 'Collate'),
    'server': ('diagrams.onprem.compute', 'Server'), 'external_service': ('diagrams.onprem.network', 'Internet'),
    'deployment_resource': ('diagrams.generic.network', 'Subnet'), 'technology': ('diagrams.generic.compute', 'Rack'),
}
BOX = ('diagrams', 'Node')  # a plain labelled box (Graphviz attributes below), for the repository's own parts

def n(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


# class names that are ordinary words: matched only as a whole name, never from one word of a longer name
GENERIC = {n(w) for w in '''security server servers storage database databases client clients user users internet action
subnet router switch mobile tablet rack compute network document documents function functions instance instances
queue cache gateway monitor monitoring search logging logs analytics backup general blank sql web api apis app apps
service services cluster node nodes identity data datacenter firewall vpn device devices display merge sort delay
decision collate container containers registry repository repositories cloud dns endpoint endpoints notification
notifications management config manager inspection preparation alert alerts machine learning events event
certificate certificates secret secrets key keys policy policies role roles account accounts'''.split()}
BY_NAME = {}
for o in INDEX:
    BY_NAME.setdefault(n(o['cls']), []).append(o)


def providers(view):
    text = ' '.join([e['name'] for e in view['elements']] + [a for e in view['elements'] for a in e.get('aliases', [])]).lower()
    hinted = [p for p, rx in PROVIDER_HINT.items() if re.search(rx, text)]
    return hinted + [p for p in BASE_ORDER if p not in hinted]


VENDOR_PROVIDER = {'amazon': 'aws', 'aws': 'aws', 'azure': 'azure', 'microsoft': 'azure', 'google': 'gcp', 'gcp': 'gcp',
                   'googlecloud': 'gcp', 'oracle': 'oci', 'oci': 'oci', 'ibm': 'ibm', 'alibaba': 'alibabacloud',
                   'alibabacloud': 'alibabacloud'}


def technology_icon(e, order):
    names = [e['name']] + e.get('aliases', [])
    tries, vendor = [], None
    for name in names:
        full = n(name)
        m = re.match(VENDOR, full)
        if m and vendor is None:
            vendor = VENDOR_PROVIDER.get(m.group(1))
        stripped = re.sub(VENDOR, '', full)
        # with a known vendor the search is limited to its icons, so a short or generic stripped name is safe
        tries += ([full] if (full not in GENERIC or m) else []) + ([stripped] if (stripped not in GENERIC or m) else [])
        tries += [n(w) for w in re.split(r'[\s/_.:-]+', name) if len(n(w)) >= 4 and n(w) not in GENERIC and n(w) != full]
    rank = {p: i for i, p in enumerate(order)}
    for t in tries:
        if (len(t) < 3 and not vendor) or len(t) < 2 or t not in BY_NAME:
            continue
        hits = BY_NAME[t]
        if vendor:  # a vendor-named element only gets that vendor's icon (Azure Function is not Firebase Functions)
            hits = [o for o in hits if o['provider'] == vendor]
            if not hits:
                continue
        hits = sorted(hits, key=lambda o: (rank.get(o['provider'], 99), o['module'], o['cls']))
        if hits[0]['provider'] in rank:  # a cloud provider's icon only when the view names that provider
            return (hits[0]['module'], hits[0]['cls'])
    return None


BOX_ATTRS = {'shape': 'box', 'style': 'rounded,filled', 'fillcolor': '#E8F1FB', 'color': '#5B7FA6', 'fixedsize': 'false',
             'width': '1.6', 'height': '0.6', 'labelloc': 'c', 'fontsize': '13', 'margin': '0.15,0.08'}
STORE_ATTRS = dict(BOX_ATTRS, shape='cylinder', fillcolor='#FDF3E1', color='#A6865B', height='0.8')
KIND_ICON = {'actor', 'client', 'server', 'external_service', 'database', 'queue'}   # kinds whose generic icon claims
# nothing false; v1.1 change K2 adds stores and queues, so an icon view does not mix logos with plain store boxes
# (Moody 2009: semiotic clarity)
STORE_KINDS = {'database', 'storage', 'cache'}
QUEUE_ATTRS = dict(BOX_ATTRS, shape='cds', fillcolor='#FDE7E1', color='#A65B5B', height='0.7')  # a queue is not a store
ICON_SHARE = 0.5  # product icons only when at least this share of a view's nodes gets one (one notation per view)
# Fixed fill per element kind (light tints of the Okabe-Ito colour-blind-safe palette), the same in every view, so a
# legend can tell kinds apart. Colored? = n -> one neutral fill.
KIND_FILL = {'subsystem': '#E8F1FB', 'service': '#E3F4EC', 'function': '#FFF6D6', 'class': '#F3E8F7', 'package': '#EDEDED',
             'database': '#FDF3E1', 'queue': '#FDE7E1', 'storage': '#FDF3E1', 'cache': '#FDE7E1',
             'deployment_resource': '#E6F4F8', 'technology': '#F1F1E6', 'external_service': '#F7F7F7', 'server': '#E6F4F8'}
KIND_GLYPH = {'actor': '👤', 'client': '🖥', 'server': '▤', 'external_service': '☁'}


def fill_of(kind, colored):
    return KIND_FILL.get(kind, '#E8F1FB') if colored else '#FFFFFF'

# Layout variants tried by the layout lint (layout_lint.py), in tie-break order. Not tuned on any view: the
# two reading directions x two edge routings that keep labels on their edges x two spacings; orthogonal routing
# only when no edge carries a label (Graphviz cannot attach labels to orthogonal edges).
VARIANTS = [dict(rankdir=r, splines=s, nodesep=ns, ranksep=rs)
            for ns, rs in (('0.6', '0.9'), ('1.0', '1.4')) for r in ('LR', 'TB') for s in ('spline', 'polyline')]
# edge merging for hub nodes (Graphviz concentrate), one more option the lint may pick; never forced
VARIANTS += [dict(v, concentrate='true') for v in VARIANTS[:4]]
ORTHO = [dict(rankdir=r, splines='ortho', nodesep='0.6', ranksep='0.9') for r in ('LR', 'TB')]


def yes(spec, field):
    return str(spec.get(field, '')).strip().lower().startswith('y')


def words(s):
    return {w for w in re.findall(r'[a-z0-9]+', re.sub(r'\([^)]*\)', ' ', s.lower())) if len(w) > 1}


def dot_text(s):
    """A label as Graphviz reads it: a backslash starts an escape (\\n, \\l, or a quote at the end), so it is doubled."""
    return s.replace('\\', '\\\\')


def wrap(s, width=18, lines=3):
    out, cur = [], ''
    for w in re.sub(r'\s+', ' ', s).strip().split(' '):
        if cur and len(cur) + 1 + len(w) > width:
            out.append(cur); cur = w
        else:
            cur = f'{cur} {w}'.strip()
    out.append(cur)
    if len(out) > lines:
        out = out[:lines]; out[-1] = out[-1][:width - 1] + '…'
    return '\n'.join(out)


def normalise(view, nested):
    """Presentation-only clean-up of the view model; every change is returned as a note.
    - a group whose only member is a single component named like the group (box around a box) is dropped and the
      member takes the group's place;
    - groups left with no member are dropped;
    - without nesting in the spec, every parent link is ignored."""
    els = {e['n']: dict(e) for e in view['elements']}
    notes = []
    if not nested:
        for e in els.values():
            e['parent'] = 0
        return els, notes
    changed = True
    while changed:
        changed = False
        kids = {}
        for e in els.values():
            kids.setdefault(e['parent'], []).append(e)
        for g in [e for e in els.values() if e.get('group') or kids.get(e['n'])]:
            ks = kids.get(g['n'], [])
            if not ks and g.get('group'):
                del els[g['n']]; notes.append(f'dropped empty group {g["name"]!r}'); changed = True; break
            if len(ks) == 1 and not kids.get(ks[0]['n']) and g.get('group'):
                a, b = words(g['name']), words(ks[0]['name'])
                if a and b and (a <= b or b <= a):
                    ks[0]['parent'] = g['parent']
                    for r in view['relations'] + (view.get('steps') or []):  # steps name the group too
                        r['from'] = ks[0]['n'] if r['from'] == g['n'] else r['from']
                        r['to'] = ks[0]['n'] if r['to'] == g['n'] else r['to']
                    del els[g['n']]
                    notes.append(f'box-in-box: group {g["name"]!r} replaced by its only member {ks[0]["name"]!r}')
                    changed = True; break
    return els, notes


def chains(steps):
    """Split ordered steps into flows: a step continues the current flow when its source was already touched by
    it; otherwise it starts a new flow. One flow -> 1, 2, 3; several -> A1, A2, B1 ..."""
    flows, seen = [], set()
    for s in steps:
        if not flows or s['from'] not in seen:
            flows.append([]); seen = {s['from']}
        flows[-1].append(s); seen |= {s['from'], s['to']}
    out = []
    for fi, f in enumerate(flows):
        for k, s in enumerate(f, 1):
            tag = f'{k}' if len(flows) == 1 else f'{chr(65 + fi % 26)}{k}'
            out.append((tag, s))
    return out


def render(view, spec, base, variant=None, outformat='png', decorate=()):
    variant = variant or VARIANTS[0]
    notation = str(spec.get('Architectural Notation', '')).lower()
    icons = 'icon' in notation
    icon_spec = icons
    shapes = str(spec.get('Shapes', '')).lower()
    order = providers(view)
    bi, no_heads = (connectors(spec)[k] for k in ('two_headed', 'no_heads'))
    labels = yes(spec, 'Explicit Connectors?')
    nested = yes(spec, 'Nested Components?')
    colored = not str(spec.get('Colored?', 'y')).strip().lower().startswith('n')
    view = json.loads(json.dumps(view))
    els, notes = normalise(view, nested)
    leaves = [e for e in els.values() if not any(k['parent'] == e['n'] for k in els.values())]
    if icons and leaves:  # one notation per view: product icons only when most nodes get one
        hits = sum(1 for e in leaves if technology_icon(e, order))
        if hits < ICON_SHARE * len(leaves):
            icons = False
            notes.append(f'notation: {hits} of {len(leaves)} nodes have a product icon (< {ICON_SHARE:.0%}): plain shapes for all')
    children = {}
    for e in els.values():
        children.setdefault(e['parent'] if e['parent'] in els else 0, []).append(e)

    def icon_for(e):
        if icons:
            hit = technology_icon(e, order)
            if hit:
                return hit, 'technology'
            if e['kind'] in KIND_ICON:
                return FALLBACK[e['kind']], 'kind'
        elif e['kind'] in ('actor', 'client'):
            return FALLBACK[e['kind']], 'kind'
        return BOX, 'box'

    chosen, imports = {}, {}
    for e in els.values():
        if children.get(e['n']):
            continue  # a container is a cluster, not a node
        (mod, cls), how = icon_for(e)
        store = how == 'box' and e['kind'] in STORE_KINDS and (icon_spec or 'cylinder' in shapes)
        queue = how == 'box' and e['kind'] == 'queue' and (icon_spec or 'cylinder' in shapes)
        chosen[e['n']] = {'module': mod, 'cls': cls, 'how': how, 'store': store, 'queue': queue}
        imports.setdefault((mod, cls), f'I{len(imports)}')

    cl_name, used = {}, {'Legend'}  # the legend's own cluster (cluster_Legend): a group is never given its name
    for e in els.values():
        if children.get(e['n']):
            lab = dot_text(re.sub(r'\s+', ' ', e['name'])[:48])  # also the cluster's name, used by lhead/ltail
            while lab in used:
                lab += ' '
            used.add(lab); cl_name[e['n']] = lab

    out = ['from diagrams import Diagram, Cluster, Edge, Node']
    out += [f'from {mod} import {cls} as {al}' for (mod, cls), al in imports.items()]
    graph = {**({'concentrate': 'true'} if variant.get('concentrate') else {}), 'pad': '0.4', 'splines': variant['splines'], 'nodesep': variant['nodesep'], 'ranksep': variant['ranksep'], 'fontsize': '14',
             'compound': 'true', 'newrank': 'true'}
    out.append(f'with Diagram("", filename={base!r}, outformat={outformat!r}, show=False, '
               f'direction={variant["rankdir"]!r}, graph_attr={graph!r}, '
               f'edge_attr={{"fontsize": "11", "fontcolor": "#33414E"}}):')
    out.append(f'    pass')

    def emit(e, depth):
        pad = '    ' * depth
        if children.get(e['n']):
            out.append(f'{pad}with Cluster({cl_name[e["n"]]!r}):')
            for k in children[e['n']]:
                emit(k, depth + 1)
            return
        c = chosen[e['n']]
        lab = repr(dot_text(wrap(e['name'])))
        if c['how'] == 'box':
            base_attrs = dict(QUEUE_ATTRS if c['queue'] else STORE_ATTRS if c['store'] else BOX_ATTRS, fillcolor=fill_of(e['kind'], colored))
            attrs = ', '.join(f'{k}={v!r}' for k, v in base_attrs.items())
            out.append(f'{pad}n{e["n"]} = {imports[(c["module"], c["cls"])]}({lab}, {attrs})')
        else:
            out.append(f'{pad}n{e["n"]} = {imports[(c["module"], c["cls"])]}({lab})')

    for e in children.get(0, []):
        emit(e, 1)

    def anchor(i):  # an edge to a cluster is attached to a member and clipped at the cluster border (lhead/ltail)
        while children.get(i):
            i = children[i][0]['n']
        return i

    def inside(i, g):  # is element i (or g itself) within group g
        while i in els:
            if i == g:
                return True
            i = els[i]['parent']
        return False

    rels = view['relations']
    steps = [s for s in (view.get('steps') or []) if s['from'] in els and s['to'] in els]
    for s in [s for s in steps if inside(s['from'], s['to']) or inside(s['to'], s['from'])]:
        notes.append(f'not drawn: step {els[s["from"]]["name"]!r} -> {els[s["to"]]["name"]!r} (one is inside the other)')
        steps.remove(s)  # dropped before numbering, so the drawn steps are numbered without gaps
    has = set()
    if view['dynamic'] and steps:
        flow = [{'from': s['from'], 'to': s['to'], 'kind': 'flow', 'label': f'{tag}. {s.get("label") or ""}'.strip()}
                for tag, s in chains(steps)]
        pairs = {frozenset((f['from'], f['to'])) for f in flow}
        rels = flow + [dict(r, context=True) for r in rels if frozenset((r['from'], r['to'])) not in pairs]
        has.add('flow')
    drawn, any_label = set(), False
    for r in rels:
        if r['from'] not in els or r['to'] not in els or (r['kind'] == 'contains' and nested):
            continue
        if inside(r['from'], r['to']) or inside(r['to'], r['from']):  # a member and its own container: no edge can
            notes.append(f'not drawn: {els[r["from"]]["name"]!r} -> {els[r["to"]]["name"]!r} (one is inside the other)')
            continue                                                   # show it (it would attach to another member)
        a, b = anchor(r['from']), anchor(r['to'])
        if a == b or (r['from'], r['to'], r.get('label')) in drawn:  # keyed on the view's ends: X->group and
            continue                                                   # X->its first member are two relations
        drawn.add((r['from'], r['to'], r.get('label')))
        text = (r.get('label') or '').replace('_', ' ') or (r['kind'].replace('_', ' ') if labels and r['kind'] != 'inherits' and not r.get('context') else '')
        both = (r.get('both') or bi) and r['kind'] not in ('flow', 'inherits')  # inheritance has one direction
        attrs = [f'label={dot_text(wrap(text, 22, 2))!r}'] if text else []
        any_label |= bool(text)
        if text and re.sub(r'\s+', ' ', wrap(text, 22, 2)).strip() in decorate:
            attrs.append('decorate="true"')
        if r['from'] in cl_name and not inside(r['to'], r['from']):  # clip at the border, unless one end is inside the other
            attrs.append(f'ltail={"cluster_" + cl_name[r["from"]]!r}')
        if r['to'] in cl_name and not inside(r['from'], r['to']):
            attrs.append(f'lhead={"cluster_" + cl_name[r["to"]]!r}')
        if r['kind'] == 'inherits':
            attrs += ['style="dashed"', 'arrowhead="empty"']; has.add('inherits')
        elif r.get('context'):
            attrs.append('style="dashed"'); has.add('context')
        elif r['kind'] != 'flow':  # scenario steps have their own legend row ('flow')
            has.add('two' if both else 'none' if no_heads else 'one')
        if no_heads and not both and r['kind'] not in ('flow', 'inherits') and not r.get('context'):
            out.append(f'    n{a} - Edge({", ".join(attrs)}) - n{b}')
        elif both:
            out.append(f'    n{a} - Edge({", ".join(attrs + ["forward=True", "reverse=True"])}) - n{b}')
        else:
            out.append(f'    n{a} >> Edge({", ".join(attrs)}) >> n{b}')

    if yes(spec, 'Legend?'):  # one HTML table: a row per symbol drawn, a row per arrow style drawn
        rows, seen = [], set()
        for e in sorted(els.values(), key=lambda e: e['kind']):
            c = chosen.get(e['n'])
            if not c:
                continue
            kind = e['kind'].replace('_', ' ')
            if c['how'] == 'technology':
                key, sw = 'tech', '<TD WIDTH="28">▣</TD>'
                kind = 'named technology (product icon)'
            elif c['how'] == 'kind':
                key, sw = ('icon', e['kind']), f'<TD WIDTH="28">{KIND_GLYPH.get(e["kind"], "◆")}</TD>'
            else:
                fill = fill_of(e['kind'], colored)
                key = ('box', fill, c['store'], c['queue'])
                sw = f'<TD WIDTH="28" BGCOLOR="{fill}" BORDER="1" STYLE="rounded"> </TD>'
            if key in seen:
                rows[[k for k, _, _ in rows].index(key)][2].add(kind)
                continue
            seen.add(key); rows.append((key, sw, {kind}))
        html = [f'<TR>{sw}<TD ALIGN="LEFT">{", ".join(sorted(ks))}{" (cylinder)" if isinstance(key, tuple) and key[0] == "box" and key[2] else " (queue shape)" if isinstance(key, tuple) and key[0] == "box" and key[3] else ""}</TD></TR>'
                for key, sw, ks in rows]
        if cl_name:
            html.append('<TR><TD WIDTH="28" BORDER="1" STYLE="dashed,rounded"> </TD><TD ALIGN="LEFT">boundary / group</TD></TR>')
        for k, glyph, text in (('one', '⟶', 'relation'), ('two', '⟷', 'two-way relation'), ('none', '—', 'relation'), ('flow', '1. ⟶', 'scenario step, in order (A1, B1: separate flows)'),
                               ('context', '- - ▷', 'relation outside the scenario'), ('inherits', '- - ▷', 'inherits (hollow head)')):
            if k in has:
                html.append(f'<TR><TD WIDTH="28">{glyph}</TD><TD ALIGN="LEFT">{text}</TD></TR>')
        tbl = '<<TABLE BORDER="1" COLOR="#AEB6BE" CELLBORDER="0" CELLSPACING="2" CELLPADDING="3"><TR><TD COLSPAN="2" ALIGN="LEFT"><B>Legend</B></TD></TR>' + ''.join(html) + '</TABLE>>'
        out.append(f'    with Cluster("Legend", graph_attr={{"style": "invis", "label": ""}}):')
        out.append(f'        Node({tbl!r}, shape="plaintext", fixedsize="false", fontsize="11")')
    return '\n'.join(out) + '\n', chosen, notes, any_label


def run_code(code, path):
    open(path, 'w').write(code)
    return subprocess.run([VENV_PY, '-I', path], capture_output=True, text=True, cwd=os.path.dirname(path))


def best_layout(view, spec, base):
    """Lay out every variant (Graphviz only, no image), lint each and keep the lowest penalty."""
    sys.path.insert(0, HERE)
    import layout_linter as layout_lint
    _, _, _, any_label = render(view, spec, base)
    tries = VARIANTS + ([] if any_label else ORTHO)
    scored = []
    for i, v in enumerate(tries):
        b = f'{base}.v{i}'
        code, *_ = render(view, spec, b, v, 'dot')
        r = run_code(code, b + '.py')
        try:
            m = layout_lint.measure(layout_lint.layout(b + '.dot')) if r.returncode == 0 else None
        except Exception:
            m = None
        for ext in ('.py', '.dot', ''):
            if os.path.exists(b + ext):
                os.remove(b + ext)
        if m:
            scored.append((layout_lint.penalty(m), i, v, m))
    scored.sort(key=lambda x: (x[0], x[1]))
    return scored


if __name__ == '__main__':
    view, spec, base = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), os.path.abspath(sys.argv[3])
    scored = best_layout(view, spec, base)
    variant = scored[0][2] if scored else VARIANTS[0]
    detached = set(scored[0][3]['detached']) if scored else set()
    code, chosen, notes, _ = render(view, spec, base, variant, decorate=detached)
    r = run_code(code, base + '.py')
    how = {}
    for c in chosen.values():
        how[c['how']] = how.get(c['how'], 0) + 1
    lint = {'chosen': variant, 'penalty': scored[0][0] if scored else None, 'metrics': scored[0][3] if scored else None,
            'tried': [[p, v] for p, _, v, _ in scored]}
    json.dump({'normalise': notes, 'layout': lint, 'icons': how}, open(base + '.render.json', 'w'), indent=1)
    print(json.dumps({'ok': r.returncode == 0 and os.path.exists(base + '.png'), 'icons': how,
                      'penalty': lint['penalty'], 'variant': variant, 'normalise': notes, 'stderr': r.stderr[-300:]}))
    sys.exit(0 if r.returncode == 0 else 1)
