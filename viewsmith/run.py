"""ViewSmith v1.1 end to end, one repository at a time (or across a multi-worker batch).

  A evidence   design/evidence_builder.py   docs, folders, config facts, ranked code facts            code
  B contract   design/contract_builder.py   concern, style, behaviour, level, size, allowed types     code
  C propose    design/component_designer.py    3 samples (think, then JSON), vote                        model
  D ground     design/grounder.py     owned files, mentions, drops, duplicate merge, folders    code
  E connect    design/connector.py    code links, then labelled connections, steps, groups      code + model
  F check      rendering/view_checker.py, rendering/view_tidy.py   checklist, fixed repairs, arrow tidy-up       code
  G render     rendering/             icons or PlantUML, layout chosen by a lint                code

A fixed workflow: each model step is one prompt with fixed inputs and a JSON schema; no model decides which step
runs next and no step loops back. Step C output already on disk (<c_dir>/<key>.json) is reused only when its inputs
(spec and inventory), model_tag, call identity and seed all match; otherwise the run stops with an error.

Usage:
  python -m viewsmith.run <repos_dir> <prepared_dir> <c_dir> <out_dir> [--server URL] --model-tag TAG [--seed N] [--repo-workers W] [--force] [key ...]
Writes <out_dir>/<key>/{spec,ground,connect,check,view,timing}.json and view.png.
"""
import argparse
import hashlib
import json
import os
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

from viewsmith.indexing.config_facts import collect
from viewsmith import jsonio, manifest
from viewsmith.guard import refuse_test
from viewsmith.llm import call_identity
from viewsmith.rendering import check_tools, draw, renderer
from viewsmith.repo import doc_texts, main_readme, repo_files
from viewsmith.rendering.view_checker import check
from viewsmith.design.connector import build_view, code_links, connect
from viewsmith.design.contract_builder import contract
from viewsmith.design.grounder import ground, owners
from viewsmith.design.component_designer import SEED, propose
from viewsmith.rendering.view_tidy import tidy


def inputs_hash(spec, inv):
    """What Step A builds the evidence from (besides the repository): a re-prepared inventory must not reuse Step C."""
    return hashlib.sha256(json.dumps([spec, inv], sort_keys=True, ensure_ascii=False).encode()).hexdigest()[:16]


def step_c(repo, spec, inv, c_dir, key, server, seed=SEED, model_tag=None, force=False):
    p = f'{c_dir}/{key}.json'
    if os.path.exists(p) and not force:
        cached = json.load(open(p, encoding='utf-8'))
        if cached.get('inputs') != inputs_hash(spec, inv):
            raise RuntimeError(f'Step C cache {p} was made from another spec or inventory (re-prepared since?); '
                               f'use --force or a fresh <c_dir>.')
        made = (cached.get('model_tag'), cached.get('call_identity'))
        if made != (model_tag, call_identity(server)):
            raise RuntimeError(
                f'Step C cache {p} was made by model_tag={made[0]!r} with {made[1]}, not by {model_tag!r} with '
                f'{call_identity(server)}; use a separate <c_dir> per model and setting.'
            )
        if cached.get('seed') is not None and cached.get('seed') != seed:
            raise RuntimeError(
                f'Step C cache {p} was generated with seed={cached.get("seed")}, not {seed}; '
                f'use a separate <c_dir> per seed run.'
            )
        return cached
    os.makedirs(c_dir, exist_ok=True)
    res = propose(repo, spec, inv, server, key, seed=seed, model_tag=model_tag)
    res['call_identity'] = call_identity(server)
    res['inputs'] = inputs_hash(spec, inv)
    jsonio.dump(res, p, indent=1, ensure_ascii=False)
    return res


def run(repo, prepared, c_dir, out, key, server, seed=SEED, model_tag=None, force=False):
    t_total0 = time.time()
    spec = json.load(open(f'{prepared}/{key}/spec.json', encoding='utf-8'))
    inv = json.load(open(f'{prepared}/{key}/clean.json', encoding='utf-8'))
    d = f'{out}/{key}'
    os.makedirs(d, exist_ok=True)
    jsonio.dump(spec, f'{d}/spec.json', indent=1, ensure_ascii=False)

    tb0 = time.time()
    _, allowed = contract(spec)                                                   # B
    t_b = round(time.time() - tb0, 3)

    h = step_c(repo, spec, inv, c_dir, key, server, seed=seed, model_tag=model_tag, force=force)  # A + C
    c_usage = h.get('usage') or {}
    t_a = c_usage.get('step_a_seconds', 0.0)
    t_c = c_usage.get('step_c_seconds', h.get('seconds', 0.0))

    td0 = time.time()
    docs, cf = doc_texts(repo), collect(repo)
    comps, glog = ground(h['components'], h['evidence'], repo, inv, docs, cf, spec, allowed)   # D
    jsonio.dump({'components': comps, 'log': glog}, f'{d}/ground.json', indent=1, ensure_ascii=False)
    t_d = round(time.time() - td0, 3)

    te0 = time.time()
    files = repo_files(repo)
    own = owners(comps, h['evidence'], files)
    links = code_links(repo, comps, own, files, cf)                               # E (code links)
    t_e_links = round(time.time() - te0, 3)

    readme = main_readme(docs)[1]
    thought, cut, conns, dyn, groups, e_usage = connect(
        server, spec, comps, links, readme, seed=seed, return_usage=True
    )                                                                             # E (model)
    t_e_model = e_usage.get('seconds', 0.0)
    view = build_view(comps, conns, links, spec, dyn, groups)
    json.dump({'connections': conns, 'groups': groups, 'thought': thought, 'thought_cut': cut, 'usage': e_usage,
               'code_links': [[comps[a]['name'], how, comps[b]['name'], n] for (a, b, how), n in links.most_common()]},
              open(f'{d}/connect.json', 'w', encoding='utf-8'), indent=1, ensure_ascii=False)

    tf0 = time.time()
    checked, report = check(view, comps, spec, allowed)                           # F
    checked, report['tidy'] = tidy(checked, spec)
    jsonio.dump(report, f'{d}/check.json', indent=1, ensure_ascii=False)
    jsonio.dump(checked, f'{d}/view.json', indent=1, ensure_ascii=False)
    t_f = round(time.time() - tf0, 3)

    tg0 = time.time()
    first = renderer(spec)                                                        # G
    ok, msg = draw(f'{d}/view.json', f'{d}/spec.json', f'{d}/view', first)
    used_renderer = first
    if not ok and first == 'plantuml':
        ok, msg = draw(f'{d}/view.json', f'{d}/spec.json', f'{d}/view', 'icons')
        used_renderer = 'icons_fallback'
    t_g = round(time.time() - tg0, 3)

    step_secs = {
        'A': t_a,
        'B': t_b,
        'C': t_c,
        'D': t_d,
        'E_links': t_e_links,
        'E_model': t_e_model,
        'F': t_f,
        'G': t_g,
        'DEFG': round(t_d + t_e_links + t_e_model + t_f + t_g, 3),
        'total_wall': round(time.time() - t_total0, 3),
    }
    timing = {
        'key': key,
        'model_tag': model_tag,
        'call_identity': call_identity(server),
        'seed': seed,
        'renderer': used_renderer,
        'rendered': ok,
        'seconds': step_secs,
        'step_c_usage': c_usage,
        'step_e_usage': e_usage,
        'total_view_prompt_tokens': int(c_usage.get('prompt_tokens', 0)) + int(e_usage.get('prompt_tokens', 0)),
        'total_view_completion_tokens': int(c_usage.get('completion_tokens', 0)) + int(e_usage.get('completion_tokens', 0)),
    }
    jsonio.dump(timing, f'{d}/timing.json', indent=1, ensure_ascii=False)

    return {'key': key, 'components': len([e for e in checked['elements'] if not e.get('group')]),
            'arrows': len(checked['relations']), 'groups': sum(1 for e in checked['elements'] if e.get('group')),
            'dropped_D': sum('drop' in x for x in glog), 'added_D': sum('add' in x for x in glog),
            'fixes_F': len(report['fixes']), 'failed_checks': [k for k, v in report['checks'].items() if v is False],
            'rendered': ok, 'seconds': step_secs}


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    for a_name in ('repos', 'prepared', 'c_dir', 'out'):
        ap.add_argument(a_name)
    ap.add_argument('keys', nargs='*')
    ap.add_argument('--server', default='http://127.0.0.1:8091')
    ap.add_argument('--model-tag', required=True, help='name of the model run; recorded, and step C output is reused only by the same model and settings')
    ap.add_argument('--seed', type=int, default=SEED, help='random seed for Steps C and E (default: 20261108)')
    ap.add_argument('--repo-workers', type=int, default=1, help='concurrent repositories (for multi-slot GPU servers)')
    ap.add_argument('--force', action='store_true', help='re-generate even if view.png exists')
    ap.add_argument('--i-mean-test', action='store_true', help='guard: the test set is run once, when approved')
    ap.add_argument('--allow-change', action='store_true', help='resume with other code or call identity')
    a = ap.parse_args()
    check_tools()
    keys = a.keys or sorted(k for k in os.listdir(a.prepared) if os.path.exists(f'{a.prepared}/{k}/clean.json'))
    refuse_test(keys, a.i_mean_test)
    manifest.write(a.out, 'viewsmith.run', a, a.server, a.allow_change)
    todo = [
        k for k in keys
        if os.path.isdir(f'{a.repos}/{k}') and (a.force or not os.path.exists(f'{a.out}/{k}/view.png'))
    ]
    if a.repo_workers <= 1:
        for k in todo:
            try:
                print(json.dumps(run(f'{a.repos}/{k}', a.prepared, a.c_dir, a.out, k, a.server,
                                     seed=a.seed, model_tag=a.model_tag, force=a.force)), flush=True)
            except Exception as e:
                print(json.dumps({'key': k, 'error': f'{type(e).__name__}: {e}'[:300]}), flush=True)
    else:
        with ThreadPoolExecutor(max_workers=a.repo_workers) as pool:
            futs = {
                pool.submit(run, f'{a.repos}/{k}', a.prepared, a.c_dir, a.out, k, a.server,
                            a.seed, a.model_tag, a.force): k
                for k in todo
            }
            for fut in as_completed(futs):
                k = futs[fut]
                try:
                    print(json.dumps(fut.result()), flush=True)
                except Exception as e:
                    print(json.dumps({'key': k, 'error': f'{type(e).__name__}: {e}'[:300]}), flush=True)
