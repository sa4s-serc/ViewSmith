"""Arrow tidy-up of a view model before drawing (rules V1, V1b, V2, V5, V8 below). Code only, no model.

Applied to the checked view (after step F) and before the renderers; every change is returned as a note.

V1 containment is nesting, not an arrow (UML / C4). A relation or step whose kind or label says containment
   (contains, hosts, deployed in, runs on, part of ...) is never drawn as an arrow. When the spec asks for nesting
   and the container can contain (a group, subsystem, server or deployment resource), the member is nested in it;
   otherwise the arrow is just dropped.
V5 direction follows the active verb. A passive label ("triggered by", "is called by") is drawn from the actor:
   the arrow is reversed and the label made active from a fixed verb table (common connector verbs, not taken from
   any repository). Unknown verbs are left as they are.
V8 dependency direction follows the named style. Clean / onion / hexagonal: dependencies point
   inward (Martin 2017); layered: from the upper layer to the one below (Buschmann et al. 1996). Applied to static
   dependency arrows between the system's own parts whose layer or ring is stated by their name or their group
   (style_roles); an arrow against the rule is reversed. Only arrows labelled with a dependency verb (uses, calls,
   imports ...) are concerned. An arrow found in the code in its direction (code_dir) is never reversed: it states what
   the code does, even where the code breaks the style. Data stores, external systems and users are left alone.
V1b platforms are containers: a cloud, network, cluster, account or region drawn as a peer node with
   a containment arrow ("executes in IBM Cloud") becomes the group of its member (C4 deployment nodes).
V2 arrow budget (Purchase: crossings grow with edge density; Moody: complexity management). Parallel relations
   between the same ordered pair are merged (labels joined). At most ceil(BUDGET x nodes) arrows are kept, chosen
   in this order: (1) arrows that keep a node connected, (2) code-backed arrows, (3) scenario steps in their order,
   (4) the rest in their given order. In a dynamic view the kept steps keep their relative order.
"""
import math
import re

BUDGET = 1.5
CONTAINERS = {'subsystem', 'server', 'deployment_resource'}
PLATFORM = re.compile(r'\b(cloud|vpc|vnet|vcn|virtual network|subnet|cluster|accounts?|region|availability zone|'
                      r'resource group|namespace|data ?cent(er|re)|on-?prem\w*|premises|kubernetes|k8s|tenant|'
                      r'environment)\b', re.I)
OWN_KINDS = {'layer', 'package', 'subsystem', 'service', 'class', 'function', 'component', 'module', 'process_step'}
DEP_VERBS = re.compile(r'^\s*(\d+\.\s*)?(uses?|depends?( on)?|calls?|invokes?|imports?|accesses|queries|requests?|'
                       r'implements?|extends?|delegates?( to)?|reads?|writes?|persists?|saves?|loads?|fetches|validates?|'
                       r'injects?|creates?)\b(?!\s*(result|response))', re.I)
# container first: "A contains B"; member first: "A deployed in B"
CONTAIN_FWD = re.compile(r'^\s*(\d+\.\s*)?(contains?|hosts?|includes?|encloses?|groups?)\b', re.I)
CONTAIN_REV = re.compile(r'^\s*(\d+\.\s*)?(is\s+)?(deployed|hosted|running|runs|lives?|located|contained|part|executes|'
                         r'executed|executing)\s+'
                         r'(in|on|within|inside|of|to)\b|^\s*(\d+\.\s*)?(inside|within|part of)\b', re.I)
ACTIVE = {'called': 'calls', 'invoked': 'invokes', 'triggered': 'triggers', 'used': 'uses', 'read': 'reads',
          'written': 'writes', 'consumed': 'consumes', 'published': 'publishes', 'sent': 'sends', 'queried': 'queries',
          'stored': 'stores', 'served': 'serves', 'accessed': 'accesses', 'requested': 'requests',
          'processed': 'processes', 'notified': 'notifies', 'loaded': 'loads', 'fetched': 'fetches',
          'handled': 'handles', 'managed': 'manages', 'monitored': 'monitors', 'routed': 'routes',
          'authenticated': 'authenticates', 'scheduled': 'schedules', 'polled': 'polls', 'updated': 'updates',
          'created': 'creates', 'configured': 'configures', 'queued': 'queues', 'forwarded': 'forwards',
          'displayed': 'displays', 'rendered': 'renders', 'indexed': 'indexes', 'analysed': 'analyses',
          'analyzed': 'analyzes', 'validated': 'validates', 'executed': 'executes', 'started': 'starts',
          'imported': 'imports', 'implemented': 'implements', 'extended': 'extends', 'inherited': 'inherits',
          'injected': 'injects', 'subscribed': 'subscribes', 'produced': 'produces', 'generated': 'generates'}
PASSIVE = re.compile(r'^\s*(?:(?:is|are|gets?)\s+)?(\w+)\s+by\b\s*(.*)$', re.I)
RECEIVES = re.compile(r'^\s*(receives?|gets?|pulls?)\s+(.*?)\s*from\b\s*(.*)$', re.I)


def _contain(r):
    text = (r.get('label') or '').strip()
    if r.get('kind') == 'contains' or CONTAIN_FWD.match(text):
        return 'fwd'
    if CONTAIN_REV.match(text):
        return 'rev'
    return None


def _active(label):
    """(new label, flip?) for a passive or receive-from label; (label, False) otherwise."""
    m = PASSIVE.match(label or '')
    if m and m.group(1).lower() in ACTIVE:
        return (ACTIVE[m.group(1).lower()] + (' ' + m.group(2) if m.group(2) else '')).strip(), True
    m = RECEIVES.match(label or '')
    if m:
        return ('sends ' + m.group(2)).strip(), True
    return label, False


def tidy(view, spec):
    view = {**view, 'elements': [dict(e) for e in view['elements']], 'relations': [dict(r) for r in view['relations']],
            'steps': [dict(s) for s in view.get('steps') or []]}
    els = {e['n']: e for e in view['elements']}
    nested = str(spec.get('Nested Components?', '')).strip().lower().startswith('y')
    notes = []

    def name(i):
        return els[i]['name'] if i in els else str(i)

    def ancestors(i):
        seen = set()
        while i in els and els[i].get('parent') and i not in seen:
            seen.add(i); i = els[i]['parent']
            yield i

    # V1 containment
    def contain(lst, what):
        keep = []
        for r in lst:
            how = _contain(r)
            if not how:
                keep.append(r); continue
            box, member = (r['from'], r['to']) if how == 'fwd' else (r['to'], r['from'])
            can = box in els and (els[box].get('group') or els[box].get('kind') in CONTAINERS
                                  or PLATFORM.search(els[box]['name']))
            if (nested and can and member in els and not els[member].get('parent')
                    and box not in (member, *ancestors(member)) and member not in ancestors(box)):
                els[member]['parent'] = box
                notes.append(f'V1 nested {name(member)!r} in {name(box)!r} instead of a {what} {r.get("label")!r}')
            else:
                notes.append(f'V1 dropped containment {what} {name(r["from"])!r} -{r.get("label") or r.get("kind")}-> {name(r["to"])!r}')
        return keep
    view['relations'] = contain(view['relations'], 'arrow')
    view['steps'] = contain(view['steps'], 'step')

    # V5 direction
    for lst in (view['relations'], view['steps']):
        for r in lst:
            new, flip = _active(r.get('label'))
            if flip:
                notes.append(f'V5 reversed {name(r["from"])!r} -{r.get("label")}-> {name(r["to"])!r} as -{new}->')
                r['from'], r['to'], r['label'] = r['to'], r['from'], new
                r['code_dir'] = False  # it recorded the old direction; the flipped arrow is not known from code

    # V8 style direction (static views only; a scenario's steps keep their order and direction)
    from viewsmith.design import style_roles
    fam = style_roles.family(spec)
    if fam in ('clean', 'layered') and not view.get('dynamic'):
        def rk(i):
            e = els.get(i)
            if not e or e.get('kind') not in OWN_KINDS and not e.get('group'):
                return None
            r = style_roles.rank(e['name'], fam)
            if r is None and e.get('parent') in els:
                r = style_roles.rank(els[e['parent']]['name'], fam)
            return r
        for r in view['relations']:
            a, b = rk(r['from']), rk(r['to'])
            if (a is None or b is None or a == b or r.get('both') or r.get('code_dir')
                    or not DEP_VERBS.match(r.get('label') or '')):
                continue
            wrong = a < b if fam == 'clean' else a > b
            if wrong:
                notes.append(f'V8 reversed {name(r["from"])!r} -{r.get("label")}-> {name(r["to"])!r}: '
                             f'{"dependencies point inward" if fam == "clean" else "upper layers use lower ones"}')
                r['from'], r['to'] = r['to'], r['from']

    # V2 merge parallel relations (same ordered pair)
    merged = {}
    for r in view['relations']:
        k = (r['from'], r['to'])
        if k in merged:
            m = merged[k]
            labs = [x for x in (m.get('label') or '').split('; ') if x]
            if r.get('label') and r['label'] not in labs and len(labs) < 2:
                m['label'] = '; '.join(labs + [r['label']])
            m['code_link'] = m.get('code_link') or r.get('code_link')
            m['code_dir'] = m.get('code_dir') or r.get('code_dir')
            m['both'] = m.get('both') or r.get('both')
            notes.append(f'V2 merged a parallel arrow {name(r["from"])!r} -> {name(r["to"])!r}')
        else:
            merged[k] = r
    view['relations'] = list(merged.values())

    # V2 budget
    nodes = [e['n'] for e in view['elements'] if not e.get('group')]
    cap = max(math.ceil(BUDGET * len(nodes)), len(nodes) - 1, 1)
    dynamic = view.get('dynamic') and view['steps']
    items = ([('s', i, s) for i, s in enumerate(view['steps'])] if dynamic else []) + \
            [('r', i, r) for i, r in enumerate(view['relations'])
             if not dynamic or not any({s['from'], s['to']} == {r['from'], r['to']} for s in view['steps'])]
    if len(items) > cap:
        def code(it):
            return bool(it[2].get('code_link') or it[2].get('basis') == 'code')
        order = sorted(items, key=lambda it: (not code(it), it[0] != 's', it[1]))
        kept, touched = [], set()
        for it in order:  # (1) connectivity first: an arrow that touches a node nobody else touches yet
            if {it[2]['from'], it[2]['to']} - touched:
                kept.append(it); touched |= {it[2]['from'], it[2]['to']}
        for it in order:
            if len(kept) >= cap:
                break
            if it not in kept:
                kept.append(it)
        dropped = [it for it in items if it not in kept]
        for it in dropped:
            notes.append(f'V2 budget ({cap} arrows for {len(nodes)} nodes): dropped {name(it[2]["from"])!r} '
                         f'-{it[2].get("label") or ""}-> {name(it[2]["to"])!r}')
        ks = {(t, i) for t, i, _ in kept}
        view['steps'] = [s for i, s in enumerate(view['steps']) if not dynamic or ('s', i) in ks]
        drop_r = {i for t, i, _ in dropped if t == 'r'}
        view['relations'] = [r for i, r in enumerate(view['relations']) if i not in drop_r]
        if dynamic:  # a relation whose pair lost all its steps goes too (it would come back as a dashed context arrow)
            pairs = {frozenset((s['from'], s['to'])) for s in view['steps']}
            dropped_pairs = {frozenset((it[2]['from'], it[2]['to'])) for it in dropped if it[0] == 's'} - pairs
            view['relations'] = [r for r in view['relations'] if frozenset((r['from'], r['to'])) not in dropped_pairs]
    return view, notes


if __name__ == '__main__':
    import json, sys
    v, n = tidy(json.load(open(sys.argv[1])), json.load(open(sys.argv[2])))
    print(json.dumps({'notes': n, 'relations': len(v['relations']), 'steps': len(v['steps'])}, indent=1))
