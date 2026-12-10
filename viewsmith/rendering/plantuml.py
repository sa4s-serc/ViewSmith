"""Renderer (component 4 of SLM-ArchView), UML notation: view model -> PlantUML -> PNG. No model.

Notation guard: every view is drawn as exactly ONE UML 2.5 diagram type, chosen from the view (never per repo):
- a dynamic view with ordered steps        -> sequence diagram: lifelines (participants) and numbered messages only;
                                              group elements are not drawn (no nested packages in a sequence diagram).
- a static view whose own elements are      -> class diagram: classes (functions as <<function>> classes), packages as
  mostly classes or functions                 namespaces. Relations: generalization <|-- (inherits/extends),
                                              realization <|.. (implements), composition *-- (contains between
                                              classes), association --> (label says has/holds/contains/owns),
                                              dependency ..> otherwise (uses/imports/calls as <<use>>/<<import>>/<<call>>).
                                              Elements of non-class kinds (actor, database, server, service ...) are
                                              omitted, and so are their relations.
- otherwise                                 -> component diagram: component, package, node, database, queue, actor,
                                              and interfaces (lollipops) when Explicit Ports/Interfaces? = y.
                                              Relations: dependency ..> for uses/imports/calls, connector --> otherwise.
Every omission is logged in <out>.guard.json and in the stdout JSON line ("guard"), with the diagram type chosen.

The spec's visual fields become switches:
- Nested Components? = y   -> parents drawn as packages / nodes / components containing their children; n -> flat.
- Connectors Direction     -> uni: one arrowhead; bi: two; no: none; on component connectors only (dependencies,
                              class relationships and sequence messages are directed in UML). Mixed values
                              (uni, bi): a reverse pair becomes one two-headed connector (spec_fields.connectors).
- Explicit Connectors? = y -> relations labelled (the label, or the UML standard stereotype of the dependency).
- Colored? = n             -> monochrome.
- Legend? = y              -> a legend of the element kinds and relation styles actually drawn.

Layout (static views): every element gets a layer by its role: users and clients first, the system and its own
parts next, data stores, queues, external services and infrastructure last. High and medium granularity run left
to right, low granularity top to bottom. An arrow between layers is written so the earlier layer comes first.

Usage: python plantuml.py <view.json> <spec.json> <out_basename>   (writes .puml, .png and .guard.json)
"""
import json
import re
import os
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))  # run as a script
from viewsmith.spec_fields import connectors  # noqa: E402

CLASS_KINDS = {'class', 'function', 'interface'}
NAMESPACE_KINDS = {'package', 'subsystem'}  # may appear in a class diagram as packages
COMP_LEAF = {'actor': 'actor', 'database': 'database', 'queue': 'queue', 'server': 'node',
             'deployment_resource': 'node', 'package': 'package', 'interface': 'interface'}  # else: component
COMP_CONTAINER = {'package': 'package', 'server': 'node', 'deployment_resource': 'node'}  # else: component
LAYER = {'actor': 0, 'client': 0, 'database': 2, 'queue': 2, 'external_service': 2, 'technology': 2,
         'deployment_resource': 2, 'server': 2}  # everything else: 1 (the system and its parts)
STEREO_DEP = {'uses': 'use', 'use': 'use', 'imports': 'import', 'import': 'import', 'calls': 'call', 'call': 'call',
              'invokes': 'call', 'creates': 'create', 'instantiates': 'instantiate'}

SAFE = False  # set on the fallback pass: labels reduced to plain characters


def layer(e, els):
    """An element's layer; a nested element takes its outermost container's layer."""
    seen = set()
    while e.get('parent') and e['parent'] in els and e['n'] not in seen:
        seen.add(e['n'])
        e = els[e['parent']]
    return LAYER.get(e['kind'], 1)


def alias(n):
    return f'E{n}'


def q(s):
    s = re.sub(r'["\n\r\t]', ' ', str(s))[:60]
    if SAFE:
        s = re.sub(r'[^\w .:/()-]', ' ', s, flags=re.UNICODE)
    return '"' + s.strip() + '"'


def plain(s):
    """A message / relation label: no quotes, no line breaks."""
    s = re.sub(r'[\n\r\t"]', ' ', str(s)).replace('_', ' ')[:60].strip()
    if SAFE:
        s = re.sub(r'[^\w .:/()-]', ' ', s, flags=re.UNICODE)
    return s


def yes(spec, field):
    return str(spec.get(field, '')).strip().lower().startswith('y')


def words(r):
    return set(re.findall(r'[a-z]+', (str(r.get('kind', '')) + ' ' + str(r.get('label') or '')).lower()))


def ancestor(a, b, els):
    """True when element b encloses element a (cycle-safe)."""
    seen = set()
    p = els.get(a, {}).get('parent')
    while p and p in els and p not in seen:
        if p == b:
            return True
        seen.add(p)
        p = els[p].get('parent')
    return False


def choose(view):
    """The one diagram type of this view."""
    if view.get('dynamic') and view.get('steps'):
        return 'sequence'
    hosts = {e.get('parent') for e in view['elements'] if e.get('parent')}
    leaves = [e for e in view['elements'] if not e.get('group') and e['n'] not in hosts]
    allowed = CLASS_KINDS | NAMESPACE_KINDS
    by_n = {e['n']: e for e in view['elements']}
    rels = [r for r in view.get('relations', []) if r.get('from') in by_n and r.get('to') in by_n and r['from'] != r['to']]
    kept_rels = [r for r in rels if by_n[r['from']]['kind'] in allowed and by_n[r['to']]['kind'] in allowed]
    if leaves and 2 * sum(e['kind'] in CLASS_KINDS for e in leaves) > len(leaves) and 2 * len(kept_rels) >= len(rels):
        return 'class'
    return 'component'


def header(spec):
    out = ['@startuml', 'skinparam shadowing false']
    if not yes(spec, 'Colored?'):
        out.append('skinparam monochrome true')
    return out


def legend(out, spec, kinds, styles):
    if yes(spec, 'Legend?') and (kinds or styles):
        out.append('legend right')
        if kinds:
            out.append('Elements: ' + ', '.join(sorted(kinds)))
        if styles:
            out.append('Relations: ' + ', '.join(sorted(styles)))
        out.append('endlegend')


# ---------------------------------------------------------------- sequence diagram
def render_sequence(view, spec, guard):
    els = {e['n']: e for e in view['elements']}
    out = header(spec) + ['autonumber', 'hide footbox']
    steps = [s for s in view['steps'] if s.get('from') in els and s.get('to') in els]
    for s in view['steps']:
        if s not in steps:
            guard.append({'what': 'message', 'from': s.get('from'), 'to': s.get('to'),
                          'reason': 'step names an unknown participant'})
    order = []
    for s in steps:
        for n in (s['from'], s['to']):
            if n not in order:
                order.append(n)
    for e in view['elements']:
        if e['n'] in order:
            continue
        if e.get('group') or e['n'] in {x.get('parent') for x in view['elements']}:
            guard.append({'what': 'element', 'n': e['n'], 'name': e['name'], 'kind': e['kind'],
                          'reason': 'group element: no nested packages in a sequence diagram'})
        else:
            order.append(e['n'])
    kinds, styles = set(), set()
    for n in order:
        e = els[n]
        if e['kind'] == 'actor':
            out.append(f'actor {q(e["name"])} as {alias(n)}')
            kinds.add('actor')
        else:
            out.append(f'participant {q(e["name"])} as {alias(n)} <<{e["kind"].replace("_", " ")}>>')
            kinds.add('participant (lifeline)')
    for s in steps:
        lab = plain(s.get('label') or '') or 'message'
        styles.add('synchronous message ->')  # a UML message is always directed, even when the spec says bi
        out.append(f'{alias(s["from"])} -> {alias(s["to"])} : {lab}')
    legend(out, spec, kinds, styles)
    out.append('@enduml')
    return out


# ---------------------------------------------------------------- class diagram
def class_relation(r, els, labels):
    """(left, arrow, right, label, style) for a class-diagram relation, UML 2.5 relationship kinds."""
    w = words(r)
    x, y = alias(r['from']), alias(r['to'])
    a, b = els[r['from']], els[r['to']]
    lab = plain(r['label']) if labels and r.get('label') else ''
    if r['kind'] in ('inherits', 'extends') or w & {'inherits', 'extends', 'inheritance', 'generalizes', 'subclass'}:
        return y, '<|--', x, '', 'generalization <|--'
    if r['kind'] in ('implements', 'realizes') or w & {'implements', 'realizes', 'realization'}:
        return y, '<|..', x, '', 'realization <|..'
    if r['kind'] == 'contains' and a['kind'] in CLASS_KINDS and b['kind'] in CLASS_KINDS:
        return x, '*--', y, lab, 'composition *--'
    if w & {'has', 'holds', 'contains', 'owns'}:
        return x, '-->', y, lab, 'association -->'
    stereo = next((STEREO_DEP[k] for k in [str(r.get('label') or '').lower().strip(), r['kind']] if k in STEREO_DEP), None)
    if labels:
        lab = f'<<{stereo}>>' if stereo and (not r.get('label') or str(r['label']).lower().strip() in STEREO_DEP) else lab
    return x, '..>', y, lab, 'dependency ..>'


def render_class(view, spec, guard):
    nested = yes(spec, 'Nested Components?')
    labels = yes(spec, 'Explicit Connectors?')
    els = {e['n']: e for e in view['elements']}
    out = header(spec) + ['hide empty members']
    if str(spec.get('Granularity', '')).strip() in ('high', 'medium'):
        out.append('left to right direction')
    keep = {}
    for e in view['elements']:
        if e['kind'] in CLASS_KINDS or e['kind'] in NAMESPACE_KINDS:
            keep[e['n']] = e
        else:
            guard.append({'what': 'element', 'n': e['n'], 'name': e['name'], 'kind': e['kind'],
                          'reason': f'{e["kind"]} is not a class-diagram element'})
    children = {}
    for e in keep.values():
        p = e.get('parent') or 0
        if p and (not nested or p not in keep or keep[p]['kind'] not in NAMESPACE_KINDS):
            if nested and p in els:
                guard.append({'what': 'nesting', 'n': e['n'], 'name': e['name'], 'parent': p,
                              'reason': f'parent {els[p]["kind"]} is not a namespace; drawn at top level'})
            p = 0
        children.setdefault(p, []).append(e)
    empty = [e for e in keep.values() if e.get('group') and not children.get(e['n'])]
    while empty:  # removed from whichever group holds it (not only the top level); its parent may empty in turn
        for g in empty:
            del keep[g['n']]
            for p in children:
                children[p] = [x for x in children[p] if x['n'] != g['n']]
            guard.append({'what': 'element', 'n': g['n'], 'name': g['name'], 'kind': g['kind'],
                          'reason': 'empty group after class-diagram filtering'})
        empty = [e for e in keep.values() if e.get('group') and not children.get(e['n'])]
    placed = {n: dict(e, parent=p) for p, ks in children.items() for e in ks for n in (e['n'],)}
    kinds, styles = set(), set()

    def emit(e, depth):
        pad = '  ' * depth
        kids = children.get(e['n'], [])
        if e['kind'] in NAMESPACE_KINDS:
            kinds.add('package')
            out.append(f'{pad}package {q(e["name"])} as {alias(e["n"])} {{')
            for k in kids:
                emit(k, depth + 1)
            out.append(f'{pad}}}')
        elif e['kind'] == 'interface':
            kinds.add('interface')
            out.append(f'{pad}interface {q(e["name"])} as {alias(e["n"])}')
        else:
            stereo = ' <<function>>' if e['kind'] == 'function' else ''
            kinds.add('class' + stereo)
            out.append(f'{pad}class {q(e["name"])} as {alias(e["n"])}{stereo}')

    for e in children.get(0, []):
        emit(e, 0)
    seen = set()
    for r in view['relations']:
        if r.get('from') not in keep or r.get('to') not in keep or r['from'] == r['to']:
            guard.append({'what': 'relation', 'from': r.get('from'), 'to': r.get('to'), 'kind': r.get('kind'),
                          'reason': 'an end is not drawn in the class diagram'})
            continue
        if nested and (ancestor(r['from'], r['to'], placed) or ancestor(r['to'], r['from'], placed)):
            guard.append({'what': 'relation', 'from': r['from'], 'to': r['to'], 'kind': r.get('kind'),
                          'reason': 'containment between container and enclosed member is shown by nesting'})
            continue
        if r['kind'] == 'contains' and nested and placed[r['to']]['parent'] == r['from']:
            continue  # shown by nesting (where it is drawn: a child moved to the top level is not nested)
        left, arrow, right, lab, style = class_relation(r, els, labels)
        line = f'{left} {arrow} {right}' + (f' : {lab}' if lab else '')
        if line in seen:
            continue
        seen.add(line)
        styles.add(style)
        out.append(line)
    legend(out, spec, kinds, styles)
    out.append('@enduml')
    return out


# ---------------------------------------------------------------- component diagram
def render_component(view, spec, guard):
    bi, no_heads = (connectors(spec)[k] for k in ('two_headed', 'no_heads'))
    labels = yes(spec, 'Explicit Connectors?')
    nested = yes(spec, 'Nested Components?')
    ports = yes(spec, 'Explicit Ports/Interfaces?')
    els = {e['n']: e for e in view['elements']}
    out = header(spec)
    if str(spec.get('Granularity', '')).strip() in ('high', 'medium'):
        out.append('left to right direction')
    children = {}
    for e in view['elements']:
        p = e.get('parent') or 0
        if p and (not nested or p not in els):
            p = 0
        children.setdefault(p, []).append(e)
    kinds, styles = set(), set()

    def emit(e, depth):
        pad = '  ' * depth
        kids = children.get(e['n'], [])
        st = '' if e['kind'] in COMP_LEAF or e['kind'] in ('component',) else f' <<{e["kind"].replace("_", " ")}>>'
        if kids:
            kw = COMP_CONTAINER.get(e['kind'], 'component')
            if kw != 'component':
                st = ''
            kinds.add(kw)
            out.append(f'{pad}{kw} {q(e["name"])} as {alias(e["n"])}{st} {{')
            for k in kids:
                emit(k, depth + 1)
            out.append(f'{pad}}}')
        else:
            kw = COMP_LEAF.get(e['kind'], 'component')
            if kw == 'package':
                kw = 'component'  # an empty package cannot be drawn on its own
                st = ' <<package>>'
            if kw != 'component':
                st = ''
            kinds.add(kw)
            out.append(f'{pad}{kw} {q(e["name"])} as {alias(e["n"])}{st}')

    top = children.get(0, [])
    members = [e for e in top if e['kind'] == 'database' and not children.get(e['n'])]
    if len(members) > 1:  # keep data stores together
        out.append('together {')
        for e in members:
            emit(e, 1)
        out.append('}')
        top = [e for e in top if e not in members]
    for e in top:
        emit(e, 0)

    rels = list(view['relations'])
    if view.get('dynamic') and view.get('steps'):  # (only reached if a caller forces it) steps as connectors
        rels = [{'from': s['from'], 'to': s['to'], 'kind': 'flow', 'label': f'{i}. {s.get("label") or ""}'}
                for i, s in enumerate(view['steps'], 1)]
    provided = {}
    seen = set()
    for r in rels:
        if r.get('from') not in els or r.get('to') not in els or r['from'] == r['to']:
            guard.append({'what': 'relation', 'from': r.get('from'), 'to': r.get('to'), 'kind': r.get('kind'),
                          'reason': 'an end is not an element of the view'})
            continue
        if r['kind'] == 'contains' and nested:
            continue
        if nested and (ancestor(r['from'], r['to'], els) or ancestor(r['to'], r['from'], els)):
            guard.append({'what': 'relation', 'from': r['from'], 'to': r['to'], 'kind': r.get('kind'),
                          'reason': 'containment between container and enclosed member is shown by nesting'})
            continue
        la, lb = layer(els[r['from']], els), layer(els[r['to']], els)
        x, y = alias(r['from']), alias(r['to'])
        w = words(r)
        lab = plain(r['label']) if labels and r.get('label') else ''
        if lab.lower() in STEREO_DEP:
            lab = f'<<{STEREO_DEP[lab.lower()]}>>'
        if r['kind'] in ('inherits', 'extends') or w & {'inherits', 'extends', 'inheritance'}:
            line, style = (f'{y} <|-- {x}', 'generalization <|--')
        elif r['kind'] in ('uses', 'imports', 'calls', 'depends', 'depends_on'):
            if labels and not r.get('label'):
                lab = f'<<{STEREO_DEP.get(r["kind"], "use")}>>'
            if ports and els[r['to']]['kind'] not in ('actor', 'database', 'queue', 'interface') \
                    and not children.get(r['to']):
                iface = provided.get(r['to'])
                if not iface:
                    iface = provided[r['to']] = f'I{r["to"]}'
                    out.append(f'interface {q("I" + els[r["to"]]["name"])} as {iface}')
                    out.append(f'{iface} - {y}')
                    kinds.add('interface (provided)')
                y = iface  # the arrow ends at the interface; its direction still follows the target's layer (lb)
            line = (f'{y} <.. {x}' if la > lb else f'{x} ..> {y}')
            style = 'dependency ..>'
        else:
            two = r.get('both') or bi
            if no_heads and not r.get('both'):
                line = f'{y} -- {x}' if la > lb else f'{x} -- {y}'
                style = 'connector --'
            elif two:
                line = f'{y} <--> {x}' if la > lb else f'{x} <--> {y}'
                style = 'connector <-->'
            else:
                line = f'{y} <-- {x}' if la > lb else f'{x} --> {y}'
                style = 'connector -->'
        if lab:
            line += f' : {lab}' if lab.startswith('<<') else f' : {q(lab)}'
        if line in seen:
            continue
        seen.add(line)
        styles.add(style)
        out.append(line)
    legend(out, spec, kinds, styles)
    out.append('@enduml')
    return out


def render(view, spec, guard=None):
    """PlantUML text of one view; `guard` (a list) collects the omissions. Returns (text, diagram type)."""
    guard = [] if guard is None else guard
    kind = choose(view)
    fn = {'sequence': render_sequence, 'class': render_class, 'component': render_component}[kind]
    return '\n'.join(fn(view, spec, guard)), kind


LINETYPES = (None, 'polyline', 'ortho')


def variants(text):
    """Fixed layout variants of a class or component diagram (same content): reading direction x line routing."""
    lr = 'left to right direction'
    flip = text.replace(lr + '\n', '') if lr in text else text.replace('\n', '\n' + lr + '\n', 1)
    labelled = bool(re.search(r'(-|\.)>?\S*\s+\S+.*\s:\s', text))
    for t in (text, flip):
        for lt in LINETYPES:
            if lt == 'ortho' and labelled:  # Graphviz cannot keep labels on orthogonal edges (as in icons.py)
                continue
            yield lt, lr in t, (t.replace('\n', f'\nskinparam linetype {lt}\n', 1) if lt else t)


def best_layout(text, diagram, base):
    """Layout lint for PlantUML (V6): PlantUML lays class and component diagrams out with Graphviz; its Graphviz
    input (-debugsvek) is measured with layout_lint, the same metrics as the icon views, and the variant with the
    lowest penalty is kept (ties: the earlier variant, i.e. the original). Sequence diagrams have no layout choice."""
    if diagram == 'sequence':
        return None
    import shutil, tempfile
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import layout_linter as layout_lint
    scored = []
    for i, (lt, lr, t) in enumerate(variants(text)):
        d = tempfile.mkdtemp(dir=os.path.dirname(os.path.abspath(base)))
        try:
            open(f'{d}/v.puml', 'w').write(t)
            subprocess.run(['plantuml', '-debugsvek', '-tsvg', 'v.puml'], cwd=d, capture_output=True, timeout=120)
            if os.path.exists(f'{d}/svek.dot'):
                m = layout_lint.measure(layout_lint.layout(f'{d}/svek.dot'))
                scored.append((layout_lint.penalty(m), i, lt, lr, t, m))
        except Exception:
            pass
        finally:
            shutil.rmtree(d, ignore_errors=True)
    if not scored:
        return {'chosen': None}
    scored.sort(key=lambda x: (x[0], x[1]))
    p, i, lt, lr, t, m = scored[0]
    return {'chosen': {'linetype': lt or 'default', 'left_to_right': lr}, 'penalty': p,
            'metrics': {k: v for k, v in m.items() if k != 'detached'},
            'tried': [[x[0], {'linetype': x[2] or 'default', 'left_to_right': x[3]}] for x in scored], 'text': t}


def check(path):
    """PlantUML's own syntax check; 0 = valid."""
    return subprocess.run(['plantuml', '-syntax'], stdin=open(path), capture_output=True, text=True)


if __name__ == '__main__':
    view, spec, base = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), sys.argv[3]
    guard = []
    text, diagram = render(view, spec, guard)
    open(base + '.puml', 'w').write(text)
    first = check(base + '.puml')
    if first.returncode != 0:  # fallback: plain-character labels, then check again
        SAFE = True
        guard = []
        text, diagram = render(view, spec, guard)
        open(base + '.puml', 'w').write(text)
    final = check(base + '.puml')
    lint = best_layout(text, diagram, base) if final.returncode == 0 else None
    if lint and lint['chosen'] is not None:
        open(base + '.puml', 'w').write(lint['text'])
    r = subprocess.run(['plantuml', '-tpng', base + '.puml'], capture_output=True, text=True)
    json.dump({'diagram': diagram, 'guard': guard, 'layout': {k: v for k, v in (lint or {}).items() if k != 'text'}},
              open(base + '.guard.json', 'w'), indent=1)
    print(json.dumps({'ok': final.returncode == 0 and r.returncode == 0, 'fallback': first.returncode != 0,
                      'diagram': diagram, 'guard': guard,
                      'syntax': final.stdout.strip()[:200], 'stderr': r.stderr[-300:]}))
    sys.exit(0 if final.returncode == 0 and r.returncode == 0 else 1)
