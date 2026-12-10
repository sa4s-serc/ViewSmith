"""Step F of the proposed approach: check the view model against the view contract, and repair it in code.

No model and no loop back to an earlier step (small models do not correct themselves well; Zhang et al. 2024):
every check either passes, is repaired here by a fixed rule, or is reported. The checklist is also a measure of the
generated view that does not use the judge.

Checks (from the spec and the contract only):
  size       number of components within the granularity's size band (repair: above the band, drop the
             component with the fewest connections, fewest owned files breaking ties, never an actor or a group
             that has members; repeat)
  types      every component type is one the contract allows
  grounded   every component has files or is named in the repository (step D) - reported
  connected  no component without connections (repair: drop an isolated one that owns no files, when the view
             stays at or above the lower size bound)
  arrows     no self-arrows, no duplicate arrows; with bidirectional connectors A->B and B->A are one two-headed
             arrow (repair)
  labels     every arrow labelled when Explicit Connectors? = y (repair: the relation kind)
  steps      dynamic view: steps present, both ends of each step in the view (repair: drop broken steps)
  nesting    nested view: at least one group with two or more members; no containment cycles (repair: a cycle is
             broken by un-nesting its last member); not nested: no groups (repair: flatten)
"""
import re
from collections import Counter

from viewsmith.names import SIZE
from viewsmith.spec_fields import connectors


def band(spec):
    lo, hi = (int(x) for x in re.findall(r'\d+', SIZE.get(str(spec.get('Granularity', '')).strip(), '8 to 16')))
    return lo, hi


def yes(spec, f):
    return str(spec.get(f, '')).strip().lower() == 'y'


def check(view, comps, spec, allowed_types):
    els = {e['n']: dict(e) for e in view['elements']}
    rels = [dict(r) for r in view['relations']]
    steps = [dict(s) for s in view.get('steps', [])]
    info = {c['name']: c for c in comps}
    res, fixes = {}, []
    lo, hi = band(spec)
    nested = yes(spec, 'Nested Components?')

    def degree():
        d = Counter()
        for r in rels:
            d[r['from']] += 1; d[r['to']] += 1
        return d

    def drop(n, why):
        fixes.append(f'drop {els[n]["name"]}: {why}')
        del els[n]
        rels[:] = [r for r in rels if n not in (r['from'], r['to'])]
        steps[:] = [s for s in steps if n not in (s['from'], s['to'])]
        for e in els.values():
            if e['parent'] == n:
                e['parent'] = 0

    # arrows: self, duplicates, reverse pairs
    bi = connectors(spec)['merge_reverse']
    seen, out = {}, []
    for r in rels:
        if r['from'] == r['to'] or r['from'] not in els or r['to'] not in els:
            fixes.append('drop self or dangling arrow'); continue
        k = (r['from'], r['to'])
        if k in seen:
            fixes.append('merge duplicate arrow'); continue
        if (r['to'], r['from']) in seen:
            if bi:
                seen[(r['to'], r['from'])]['both'] = True; fixes.append('merge reverse arrows into one two-headed arrow')
                continue
        seen[k] = r; out.append(r)
    rels[:] = out
    res['arrows'] = True

    # connected: drop isolated parts without files while the view stays big enough
    real = lambda: [n for n, e in els.items() if not e.get('group')]
    d = degree()
    kids = Counter(e['parent'] for e in els.values())
    for n in sorted(real(), key=lambda n: info.get(els[n]['name'], {}).get('files', 0)):
        if d[n] == 0 and not kids[n] and not info.get(els[n]['name'], {}).get('files') \
                and len(real()) > lo and els[n]['kind'] != 'actor':
            drop(n, 'no connections and no files')
    d = degree()

    # size: above the band, drop the weakest
    while len(real()) > hi:
        cand = [n for n in real() if els[n]['kind'] != 'actor' and not kids[n]]
        if not cand:
            break
        n = min(cand, key=lambda n: (d[n], info.get(els[n]['name'], {}).get('files', 0)))
        drop(n, f'more than {hi} components'); d = degree()
    kids = Counter(e['parent'] for e in els.values())
    res['connected'] = all(d[n] or kids[n] for n in real())  # after the size repair, which can strand a neighbour
    res['size'] = lo <= len(real()) <= hi
    res['size_n'] = len(real())

    res['types'] = all(info.get(e['name'], {}).get('type', 'layer') in allowed_types for e in els.values()
                       if not e.get('group'))
    res['grounded'] = all(info[e['name']].get('ground') for e in els.values() if e['name'] in info)

    # labels
    if yes(spec, 'Explicit Connectors?'):
        for r in rels:
            if not str(r.get('label', '')).strip():
                r['label'] = r['kind'].replace('_', ' '); fixes.append('label an unlabelled arrow')
    res['labels'] = all(str(r.get('label', '')).strip() for r in rels) if yes(spec, 'Explicit Connectors?') else True

    # steps
    if view.get('dynamic'):
        steps[:] = [s for s in steps if s['from'] in els and s['to'] in els and s['from'] != s['to']]
        res['steps'] = bool(steps)

    # nesting: cycles, empty groups, flatten when not nested
    for n, e in els.items():
        path, cur, p = {n}, n, e['parent']
        while p and p in els:
            if p in path:  # cur's parent closes the loop: un-nest cur, the cycle's last member (not n, which may only lead into it)
                fixes.append(f'break containment cycle at {els[cur]["name"]}'); els[cur]['parent'] = 0; break
            path.add(p); cur, p = p, els[p]['parent']
    kids = Counter(e['parent'] for e in els.values() if e['parent'])
    for n in [n for n, e in els.items() if e.get('group') and kids[n] == 0]:
        drop(n, 'empty group')
    if not nested:
        for e in els.values():
            if e['parent']:
                e['parent'] = 0; fixes.append('flatten: the view is not nested')
    kids = Counter(e['parent'] for e in els.values() if e['parent'])
    res['nesting'] = (max(kids.values(), default=0) >= 2) if nested else True

    checked = dict(view, elements=list(els.values()), relations=rels, steps=steps if view.get('dynamic') else [])
    return checked, {'checks': res, 'fixes': fixes}
