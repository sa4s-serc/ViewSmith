"""Step E: connect the components.

1. Code links (no model), counted per component pair:
   - imports: a file of A imports a file of B (repo.resolve_imports);
   - uses: a code or config file of A names an infrastructure component B;
   - relations declared in infrastructure code (Terraform references, compose depends_on, triggers).
2. The model (think, then JSON under a schema whose ends are the component names) picks the connections the view
   needs and labels them; for dynamic views it orders them as the steps of the main scenario; for nested views it
   also gives the groups. Each connection records its basis (code or docs).
"""
import json
import os
import re
from collections import Counter

from viewsmith.design.grounder import INFRA
from viewsmith.design.component_designer import GIVEN
from viewsmith.llm import ask_with_usage
from viewsmith.names import name_words
from viewsmith.spec_fields import connectors
from viewsmith.repo import CODE_EXT, resolve_imports

MAP = {'layer': 'subsystem', 'external_system': 'external_service', 'data_store': 'database', 'process_step': 'function'}
README_WORDS = 600
MAX_LINKS = 40

SYSTEM = """You are a software architect. The components of ONE architecture view are already chosen.
Decide how they are connected in this view: which component uses, calls, sends to or depends on which, with a short
label for each connection. Use the code links found in the repository and the documentation; do not invent
connections that neither supports."""


def fact_owner(fact, comps, own):
    """The component a config fact belongs to: the one its name words name (a single match), else the owner of the
    file that declares it."""
    fw = set().union(*(name_words({'name': n}) for n in fact['names'])) if fact['names'] else set()
    hits = [i for i, c in enumerate(comps) if fw & name_words(c)]
    if len(hits) == 1:
        return hits[0]
    return own.get(fact['files'][0].split(':')[0]) if fact['files'] else None


def code_links(repo, comps, own, files, cf=None):
    cache = {}
    links = Counter()
    code = [f for f in files if f.lower().endswith(CODE_EXT)]
    for f, targets in resolve_imports(repo, code, cache).items():
        for t in sorted(targets):  # a set: sorted so the prompt's link order does not depend on PYTHONHASHSEED
            a, b = own.get(f), own.get(t)
            if a is not None and b is not None and a != b:
                links[(a, b, 'imports')] += 1
    infra = [(i, name_words(c)) for i, c in enumerate(comps) if c['type'] in INFRA]
    for f, a in own.items():
        if not infra:
            break
        try:
            text = open(os.path.join(repo, f), encoding='utf-8', errors='ignore').read(200_000).lower()
        except OSError:
            continue
        for b, ws in infra:
            if b != a and any(re.search(rf'\b{re.escape(w)}', text) for w in ws):
                links[(a, b, 'uses')] += 1
    # relations declared in infrastructure code (Terraform references, compose depends_on, serverless
    # and Azure Functions triggers), lifted to the components that the two facts belong to
    for r in (cf.relations if cf is not None else []):
        fa, fb = cf.elements.get(r['source']), cf.elements.get(r['target'])
        if not fa or not fb:
            continue
        a, b = fact_owner(fa, comps, own), fact_owner(fb, comps, own)
        if a is not None and b is not None and a != b:
            links[(a, b, r['kind'].replace('_', ' '))] += 1
    return links


def prompt(spec, comps, links, readme):
    view = '\n'.join(f'{f}: {spec.get(f, "")}' for f in ['Repository Name'] + GIVEN)
    cl = '\n'.join(f'- {c["name"]} ({c["type"]}): {c["responsibility"]}' for c in comps)
    ll = '\n'.join(f'- {comps[a]["name"]} {how} {comps[b]["name"]} ({n} file{"s" if n > 1 else ""})'
                   for (a, b, how), n in links.most_common(MAX_LINKS)) or '- none found'
    dyn = 'dynamic' in str(spec.get('Behavior', '')).lower()
    task = ('This view shows behaviour: also decide the order of the connections as the numbered steps of the main '
            'scenario.' if dyn else 'This view is static: connections are dependencies or uses, without order.')
    return (f'# View specification\n{view}\n\n# Components of the view\n{cl}\n\n'
            f'# Code links found between their parts\n{ll}\n\n'
            f'# Documentation (README excerpt)\n{" ".join(readme.split()[:README_WORDS])}\n\n{task}\n\n'
            'First think briefly, in plain text and at most 200 words: how do these components work together, which '
            'connections does this view need, and what supports each (a code link above, or the documentation)? '
            'Every component should take part in at least one connection that the code links or the documentation '
            'support; a component with none does not belong in the view.'), dyn


def connect(server, spec, comps, links, readme, seed=20261108, return_usage=False):
    user, dyn = prompt(spec, comps, links, readme)
    if len(comps) < 2:  # nothing to connect; an enum of 0 or 1 names breaks the server's grammar
        empty_u = {'think_prompt_tokens': 0, 'think_completion_tokens': 0, 'json_prompt_tokens': 0,
                   'json_completion_tokens': 0, 'prompt_tokens': 0, 'completion_tokens': 0,
                   'reask': False, 'seconds': 0.0}
        return ('', False, [], dyn, [], empty_u) if return_usage else ('', False, [], dyn, [])
    msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': user}]
    thought, fin, u_think, dt_think = ask_with_usage(server, msgs, 1200, 0.3, seed)
    names = [c['name'] for c in comps]
    item = {'type': 'object', 'required': ['from', 'to', 'label', 'basis'], 'properties': {
        'from': {'type': 'string', 'enum': names}, 'to': {'type': 'string', 'enum': names},
        'label': {'type': 'string', 'maxLength': 40}, 'basis': {'type': 'string', 'enum': ['code', 'docs']}}}
    schema = {'type': 'object', 'required': ['connections'], 'properties': {
        'connections': {'type': 'array', 'minItems': 1, 'maxItems': 30, 'items': item}}}
    nested = str(spec.get('Nested Components?', '')).strip().lower() == 'y'
    ask_groups = ''
    if nested:  # the spec asks for nesting: the model also groups the components (host, cloud, layer, subsystem)
        schema['required'].append('groups')
        schema['properties']['groups'] = {'type': 'array', 'maxItems': 8, 'items': {
            'type': 'object', 'required': ['name', 'members'], 'properties': {
                'name': {'type': 'string', 'maxLength': 40},
                'members': {'type': 'array', 'minItems': 1, 'items': {'type': 'string', 'enum': names}}}}}
        ask_groups = (' The view nests components: also give the groups that contain them (for example the host, '
                      'cloud, cluster, layer or subsystem they belong to); a group may be one of the components.')
    msgs += [{'role': 'assistant', 'content': thought},
             {'role': 'user', 'content': 'Now give the connections as JSON, using your reasoning above'
                                         + (', in scenario order' if dyn else '') + '.' + ask_groups}]
    out, fin2, u_json, dt_json = ask_with_usage(server, msgs, 2000, 0.0, seed, schema, schema_name='connections')
    reask = False
    if fin2 == 'length':  # cut off: asked once more with a larger budget (mechanical, as in step C)
        reask = True
        msgs[-1] = dict(msgs[-1], content=msgs[-1]['content'] + ' Keep each label under 5 words.')
        out, fin2, u_re, dt_re = ask_with_usage(server, msgs, 5000, 0.0, seed + 1000, schema, schema_name='connections')
        u_json['prompt_tokens'] += u_re['prompt_tokens']
        u_json['completion_tokens'] += u_re['completion_tokens']
        dt_json = round(dt_json + dt_re, 3)
        u_json['cut_in_thinking'] = u_json.get('cut_in_thinking') or u_re.get('cut_in_thinking')
    if fin2 == 'length':  # cut off twice: no valid JSON to read
        raise RuntimeError(f'the connections answer was cut off twice ('
                           f'{"in the thinking: raise ARCHVIEW_THINK_BUDGET" if u_json.get("cut_in_thinking") else "too long"})')
    res = json.loads(out)
    usage = {
        'think_prompt_tokens': u_think['prompt_tokens'],
        'think_completion_tokens': u_think['completion_tokens'],
        'json_prompt_tokens': u_json['prompt_tokens'],
        'json_completion_tokens': u_json['completion_tokens'],
        'prompt_tokens': u_think['prompt_tokens'] + u_json['prompt_tokens'],
        'completion_tokens': u_think['completion_tokens'] + u_json['completion_tokens'],
        'reask': reask,
        'thought_cut_in_thinking': bool(u_think.get('cut_in_thinking')),
        'json_cut_in_thinking': bool(u_json.get('cut_in_thinking')),
        'max_tokens_capped': u_think.get('max_tokens_capped') or u_json.get('max_tokens_capped'),
        'seconds': round(dt_think + dt_json, 3),
        'model': u_json.get('model') or u_think.get('model', ''),
    }
    if return_usage:
        return thought, fin == 'length', res['connections'], dyn, res.get('groups', []), usage
    return thought, fin == 'length', res['connections'], dyn, res.get('groups', [])


def build_view(comps, conns, links, spec, dyn, groups=()):
    idx = {c['name']: i for i, c in enumerate(comps)}
    els = [{'n': i + 1, 'key': f'c{i + 1}', 'name': c['name'], 'kind': MAP.get(c['type'], c['type']), 'parent': 0,
            'files': [], 'aliases': [], 'defined': True} for i, c in enumerate(comps)]
    for g in groups:  # a group named like a component is that component; otherwise a new container element
        members = [idx[m] for m in dict.fromkeys(g['members']) if m in idx]
        if g['name'] in idx:
            p = idx[g['name']] + 1
            members = [m for m in members if m + 1 != p]
        else:
            p = len(els) + 1
            els.append({'n': p, 'key': f'g{p}', 'name': g['name'], 'kind': 'subsystem', 'parent': 0, 'files': [],
                        'aliases': [], 'defined': True, 'group': True})
        for m in members:
            if els[m]['parent'] == 0 and m + 1 != p:
                els[m]['parent'] = p
    bi = connectors(spec)['merge_reverse']
    rels, steps, seen = [], [], {}
    for c in conns:
        a, b = idx[c['from']], idx[c['to']]
        if a == b:
            continue
        # code_link: the code links the two parts (either way); code_dir: it has this arrow in this direction
        coded = any((x, y) in ((a, b), (b, a)) for x, y, _ in links)
        steps.append({'from': a + 1, 'to': b + 1, 'label': c['label']})
        if (a, b) in seen:
            continue
        if (b, a) in seen and bi:  # one two-headed arrow; otherwise the reverse is kept as its own arrow
            seen[(b, a)]['both'] = True
            continue
        seen[(a, b)] = {'from': a + 1, 'to': b + 1, 'kind': 'uses', 'label': c['label'], 'basis': c['basis'],
                        'code_link': coded, 'code_dir': any((x, y) == (a, b) for x, y, _ in links)}
        rels.append(seen[(a, b)])
    return {'dynamic': dyn, 'elements': els, 'relations': rels, 'steps': steps if dyn else []}
