"""Step C: the model proposes the view's components. Three samples, then a vote.

Each sample is two calls (think, then format): free reasoning at temperature 0.7, then JSON under a schema whose
types are the contract's allowed types and whose evidence ids must be D/F/C/K numbers. The three samples are merged
by a vote over names and evidence; the view keeps as many components as the median sample proposed.
"""
import json
import re
import time
from collections import Counter
from concurrent.futures import ThreadPoolExecutor

from viewsmith.design import contract_builder as view_contract
from viewsmith.design.evidence_builder import evidence, evidence_text, haystack
from viewsmith.llm import ask_with_usage, is_vllm
from viewsmith.names import name_words, similar, words

SAMPLES = 3
SEED = 20261108
GIVEN = ['Concern', 'Behavior', 'Granularity', 'Components Nature', 'Connectors Nature', 'QAs', 'Architecture Scope',
         'Architectural Notation', 'Architectural Styles', 'Shapes', 'Colored?', 'Connectors Direction', 'Legend?',
         'Nested Components?', 'Explicit Ports/Interfaces?', 'Explicit Connectors?']  # + Repository Name

SYSTEM = """You are a software architect. You will design ONE architecture view of a repository.
Decide which components the view shows, at the level of detail the view asks for. A component may be an abstraction
over several parts of the code (for example "Frontend", "Order service", "Persistence layer") or a single important
part (a database, a message broker, an external API). Every component must be supported by the numbered evidence."""


def one_sample(server, spec, ev, seed):
    view = '\n'.join(f'{f}: {spec.get(f, "")}' for f in ['Repository Name'] + GIVEN)
    rules, types = view_contract.contract(spec)
    user = (f'# View specification\n{view}\n\n# What the view must contain\n{rules}\n\n'
            f'# Evidence from the repository\n{evidence_text(ev)}\n\n'
            'First think briefly, in plain text and at most 250 words: what does this system do, which parts does THIS '
            'view need at this level of detail, and which evidence supports each part? If the evidence does not support '
            'a part, leave it out.')
    msgs = [{'role': 'system', 'content': SYSTEM}, {'role': 'user', 'content': user}]
    thought, fin, u_think, dt_think = ask_with_usage(server, msgs, 1500, 0.7, seed)
    schema = {'type': 'object', 'required': ['components'], 'properties': {'components': {
        'type': 'array', 'minItems': 1, 'maxItems': 24, 'items': {
            'type': 'object', 'required': ['name', 'type', 'responsibility', 'evidence'], 'properties': {
                'name': {'type': 'string', 'maxLength': 50},
                'type': {'type': 'string', 'enum': types},
                'responsibility': {'type': 'string', 'maxLength': 140},
                'evidence': {'type': 'array', 'maxItems': 6, 'items': {'type': 'string', 'pattern': r'^[DFCK][0-9]+$'}}}}}}}
    msgs += [{'role': 'assistant', 'content': thought},
             {'role': 'user', 'content': 'Now give the components of the view as JSON, using your reasoning above. '
                                         'Cite evidence by its number (for example D1, F3, C2, K5).'}]
    out, fin2, u_json, dt_json = ask_with_usage(server, msgs, 4000, 0.0, seed, schema, schema_name='components')
    reask = False
    if fin2 == 'length':  # cut off: asked once more for a shorter answer (no other retry)
        reask = True
        msgs[-1] = dict(msgs[-1], content=msgs[-1]['content'] + ' Keep each responsibility under 12 words.')
        out, fin2, u_re, dt_re = ask_with_usage(server, msgs, 4000, 0.0, seed + 1000, schema, schema_name='components')
        u_json['prompt_tokens'] += u_re['prompt_tokens']
        u_json['completion_tokens'] += u_re['completion_tokens']
        dt_json = round(dt_json + dt_re, 3)
        u_json['cut_in_thinking'] = u_json.get('cut_in_thinking') or u_re.get('cut_in_thinking')
    if fin2 == 'length':  # cut off twice: no valid JSON to read
        raise RuntimeError(f'the components answer was cut off twice ('
                           f'{"in the thinking: raise ARCHVIEW_THINK_BUDGET" if u_json.get("cut_in_thinking") else "too long"})')
    return {
        'thought': thought,
        'thought_cut': fin == 'length',
        'components': json.loads(out)['components'],
        'usage': {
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
        },
    }


def same_part(a, b):
    """v1.1 change C1: two proposals from different samples are the same component when their names are similar, when
    the distinctive words of one name are all in the other ('Nginx' / 'Web Server (Nginx/HTTPD)'), or when they cite
    mostly the same specific evidence (entity resolution by name and evidence; the README, cited by nearly every
    proposal, does not count as specific evidence)."""
    if similar(a['name'], b['name']):
        return True
    wa, wb = words(a['name']), words(b['name'])
    if wa and wb and (wa <= wb or wb <= wa):
        return True
    ea = {e for e in a.get('evidence', []) if e != 'D1'}
    eb = {e for e in b.get('evidence', []) if e != 'D1'}
    return len(ea & eb) >= 2 and len(ea & eb) / len(ea | eb) >= 0.5 and (a['type'] == 'actor') == (b['type'] == 'actor')


def vote(samples):
    """Clusters the proposals of all samples (same_part), then selects the view's components."""
    clusters = []  # each: list of (sample index, component)
    for s, smp in enumerate(samples):
        for c in smp['components']:
            for cl in clusters:
                if any(same_part(c, x) for _, x in cl) and (s not in {i for i, _ in cl} or
                                                            any(similar(c['name'], x['name']) for _, x in cl)):
                    cl.append((s, c)); break
            else:
                clusters.append([(s, c)])
    return select(samples, clusters)


def select(samples, clusters):
    """Majority clusters, then a fill to the median sample size. A majority vote over sets keeps roughly their
    intersection, so views came out smaller than any sample; the view therefore keeps as many components as the
    median sample proposed: majority clusters first, then the best supported minority clusters (most votes, then most
    cited evidence) that cite specific evidence or are actors, and are not near twins of a chosen one."""
    need = len(samples) // 2 + 1
    sizes = sorted(len(smp['components']) for smp in samples)
    target = sizes[len(sizes) // 2] if sizes else 0
    nv = lambda cl: len({i for i, _ in cl})  # samples that proposed it
    order = sorted(clusters, key=lambda cl: (-nv(cl), -len({e for _, x in cl for e in x['evidence'] if e != 'D1'})))
    chosen = [cl for cl in order if nv(cl) >= need]
    for cl in order:
        if len(chosen) >= target:
            break
        if any(cl is c for c in chosen) or any(same_part(cl[0][1], c[0][1]) for c in chosen):
            continue
        if nv(cl) < need and (any(e != 'D1' for _, x in cl for e in x['evidence']) or cl[0][1]['type'] == 'actor'):
            chosen.append(cl)
    kept = []
    for cl in chosen:
        names = Counter(x['name'] for _, x in cl)
        types = Counter(x['type'] for _, x in cl)
        kept.append({'name': names.most_common(1)[0][0], 'type': types.most_common(1)[0][0],
                     'responsibility': cl[0][1]['responsibility'], 'votes': len({i for i, _ in cl}),
                     'evidence': sorted({e for _, x in cl for e in x['evidence']}),
                     'variants': sorted(names)})
    return kept, [{'name': cl[0][1]['name'], 'votes': len({i for i, _ in cl})}  # votes: distinct samples, as kept
                  for cl in clusters if not any(cl is c for c in chosen)]


def evidence_check(c, ev, hay):
    """Recorded with each kept component (no decision uses it): do the cited ids exist, does a cited item share a
    name word with the component, and does a name word appear anywhere in the repository?"""
    ws = name_words(c)
    valid = [e for e in c['evidence'] if e[0] in ev and 0 < int(e[1:]) <= len(ev[e[0]])]
    texts = [' '.join(ev[e[0]][int(e[1:]) - 1]).lower() for e in valid]
    cited_ok = any(re.search(rf'\b{re.escape(w)}', t) for t in texts for w in ws)
    found = any(re.search(rf'\b{re.escape(w)}', hay) for w in ws)
    return {'cited_valid': len(valid), 'cited_bad': len(c['evidence']) - len(valid), 'cited_ok': cited_ok,
            'found': found}


def propose(repo, spec, inv, server, key=None, seed=SEED, model_tag=None):
    """Steps A and C for one repository. Returns the record that is saved as <c_dir>/<key>.json."""
    ta0 = time.time()
    ev, readme, docs, cf = evidence(repo, inv, spec)
    hay = haystack(repo, inv, docs, cf)
    step_a_sec = round(time.time() - ta0, 3)
    t0 = time.time()
    if is_vllm(server):  # independent samples, each with its own seed: sent together so the server batches them
        with ThreadPoolExecutor(max_workers=SAMPLES) as pool:
            samples = list(pool.map(lambda k: one_sample(server, spec, ev, seed + k), range(SAMPLES)))
    else:  # llama.cpp: one after another, as in the v1.1 runs (its prompt cache then sees the same order)
        samples = [one_sample(server, spec, ev, seed + k) for k in range(SAMPLES)]
    kept, dropped = vote(samples)
    for c in kept:
        c.update(evidence_check(c, ev, hay))
    step_c_sec = round(time.time() - t0, 3)
    usage = {
        'think_prompt_tokens': sum(s.get('usage', {}).get('think_prompt_tokens', 0) for s in samples),
        'think_completion_tokens': sum(s.get('usage', {}).get('think_completion_tokens', 0) for s in samples),
        'json_prompt_tokens': sum(s.get('usage', {}).get('json_prompt_tokens', 0) for s in samples),
        'json_completion_tokens': sum(s.get('usage', {}).get('json_completion_tokens', 0) for s in samples),
        'prompt_tokens': sum(s.get('usage', {}).get('prompt_tokens', 0) for s in samples),
        'completion_tokens': sum(s.get('usage', {}).get('completion_tokens', 0) for s in samples),
        'reasks': sum(1 for s in samples if s.get('usage', {}).get('reask')),
        'step_a_seconds': step_a_sec,
        'step_c_seconds': step_c_sec,
        'model': next((s.get('usage', {}).get('model') for s in samples if s.get('usage', {}).get('model')), ''),
    }
    return {
        'key': key,
        'model_tag': model_tag,
        'seed': seed,
        'granularity': spec.get('Granularity'),
        'components': kept,
        'minority': dropped,
        'samples': samples,
        'evidence': ev,
        'seconds': round(step_c_sec),
        'usage': usage,
    }
