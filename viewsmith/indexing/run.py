"""Prepares one repository (or a full batch of repositories) for the pipeline:
writes <out>/<key>/{spec,selection,extract_log,inventory,clean,prepare_meta}.json.

  file_selector  -> which files are read                         (no model, Step 1)
  fact_extractor -> architecture facts per file, merged          (model, Step 2)
  config_facts   -> facts parsed from infrastructure and config  (no model, Step 3)
  inventory_clean-> the cleaned fact inventory                   (no model, Step 4)

Single-repo usage:
  python -m viewsmith.indexing.run <repo_dir> <spec.json> <out_dir> [--server URL] --model-tag TAG [--budget 400] [--workers 1]

Batch usage (330-repo pipeline):
  python -m viewsmith.indexing.run --batch <repos_dir> <specs_dir> <out_dir> [--server URL] --model-tag TAG [--budget 400] [--workers 1] [--force] [key ...]
"""
import argparse
import json
import os
import time

from viewsmith.indexing import file_selector
from viewsmith.indexing.config_facts import add_to, collect
from viewsmith.indexing.fact_extractor import extract, merge
from viewsmith.indexing.fact_inventory import clean
from viewsmith import jsonio
from viewsmith.guard import refuse_test
from viewsmith.llm import call_identity

WITHHELD = ('Technologies', 'Design Overlays', 'Notes', 'Image URL')  # describe the reference image: never used


def prepare(repo, spec, out, server, budget=400, tag='slm', workers=1):
    t_start = time.time()
    key = os.path.basename(os.path.normpath(repo))
    d = os.path.join(out, key)
    os.makedirs(d, exist_ok=True)
    spec = {k: v for k, v in spec.items() if k not in WITHHELD}
    jsonio.dump(spec, f'{d}/spec.json', indent=1, ensure_ascii=False)

    t0 = time.time()
    selection = f'{d}/selection.json'
    sel_data = file_selector.select(repo, budget)
    jsonio.dump(sel_data, selection, indent=1, ensure_ascii=False)
    t_select = round(time.time() - t0, 3)

    t0 = time.time()
    per_file, log = extract(repo, selection, server, tag, d, workers=workers)
    jsonio.dump(log, f'{d}/extract_log.json', indent=1, ensure_ascii=False)
    inv = merge(per_file)
    t_extract = round(time.time() - t0, 3)

    t0 = time.time()
    add_to(inv, collect(repo))
    jsonio.dump(inv, f'{d}/inventory.json', indent=1, ensure_ascii=False)
    t_config = round(time.time() - t0, 3)

    t0 = time.time()
    passing = [x for x in log if x.get('passing')]
    if passing:  # no clean.json: a resumed run prepares this repository again and asks only the failed chunks
        raise RuntimeError(f'{len(passing)} extraction calls failed for a passing reason (e.g. {passing[0]["error"]}); '
                           f'run again to retry them')
    cl = clean(inv, repo)
    t_clean = round(time.time() - t0, 3)

    meta = {
        'key': key,
        'model_tag': tag,
        'call_identity': call_identity(server),
        'budget': budget,
        'selected_files': sel_data['counts']['selected'],
        'selected_words': sel_data['counts']['selected_words'],
        'calls': len(log),
        'splits': sum(int(x.get('splits', 0)) for x in log),
        'errors': sum(1 for x in log if x.get('error')),
        'partial_errors': sum(len(x.get('partial_errors') or []) for x in log),
        'prompt_tokens': sum(int(x.get('prompt_tokens', 0)) for x in log),
        'completion_tokens': sum(int(x.get('completion_tokens', 0)) for x in log),
        'inventory_elements': len(inv['elements']),
        'clean_elements': len(cl['elements']),
        'seconds': {
            'step1_select': t_select,
            'step2_extract': t_extract,
            'step3_config_facts': t_config,
            'step4_inventory_clean': t_clean,
            'total': round(time.time() - t_start, 3),
        },
    }
    jsonio.dump(meta, f'{d}/prepare_meta.json', indent=1, ensure_ascii=False)
    jsonio.dump(cl, f'{d}/clean.json', indent=1, ensure_ascii=False)  # last: clean.json marks the repository prepared
    return {
        'key': key,
        'files': len(log),
        'errors': meta['errors'],
        'inventory': meta['inventory_elements'],
        'clean': meta['clean_elements'],
        'prompt_tokens': meta['prompt_tokens'],
        'completion_tokens': meta['completion_tokens'],
        'seconds': meta['seconds']['total'],
    }


def check_reuse(out, key, tag, server):
    """A prepared repository is reused only by a run with the same model tag and call identity (llm.call_identity);
    otherwise this raises, rather than mixing one model's facts into another model's run."""
    meta_path = os.path.join(out, key, 'prepare_meta.json')
    meta = json.load(open(meta_path, encoding='utf-8')) if os.path.exists(meta_path) else {}
    made = {'model_tag': meta.get('model_tag'), 'call_identity': meta.get('call_identity')}
    now = {'model_tag': tag, 'call_identity': call_identity(server)}
    if made != now:
        raise RuntimeError(f'{out}/{key} was prepared by {made}, not {now}: use another prepared folder '
                           f'(or --force to redo it)')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('first', help='repo_dir (single mode) OR repos_dir (with --batch)')
    ap.add_argument('second', help='spec.json (single mode) OR specs_dir (with --batch)')
    ap.add_argument('out', help='output prepared directory')
    ap.add_argument('keys', nargs='*', help='optional subset of repo keys in --batch mode')
    ap.add_argument('--batch', action='store_true', help='process all repositories in repos_dir')
    ap.add_argument('--server', default='http://127.0.0.1:8091')
    ap.add_argument('--model-tag', required=True, help='name of the model run (e.g. qwen3.5-4b-think); recorded and checked')
    ap.add_argument('--budget', type=int, default=400)
    ap.add_argument('--workers', type=int, default=1, help='parallel file chunks; match llama-server -np')
    ap.add_argument('--i-mean-test', action='store_true', help='guard: the test set is run once, when approved')
    ap.add_argument('--force', action='store_true', help='re-run even if clean.json already exists')
    a = ap.parse_args()
    refuse_test(a.keys or ([os.path.basename(os.path.normpath(a.first))] if not a.batch else
                [os.path.splitext(f)[0] for f in os.listdir(a.second) if f.endswith('.json')]), a.i_mean_test)

    if not a.batch:
        spec_obj = json.load(open(a.second, encoding='utf-8'))
        print(json.dumps(prepare(a.first, spec_obj, a.out, a.server, a.budget, a.model_tag, a.workers)), flush=True)
    else:
        keys = a.keys or sorted(
            os.path.splitext(f)[0] for f in os.listdir(a.second) if f.endswith('.json')
        )
        for k in keys:
            repo_dir = os.path.join(a.first, k)
            spec_path = os.path.join(a.second, f'{k}.json')
            done_path = os.path.join(a.out, k, 'clean.json')
            if not os.path.isdir(repo_dir) or not os.path.isfile(spec_path):
                continue
            if os.path.exists(done_path) and not a.force:
                check_reuse(a.out, k, a.model_tag, a.server)
                continue
            try:
                spec_obj = json.load(open(spec_path, encoding='utf-8'))
                res = prepare(repo_dir, spec_obj, a.out, a.server, a.budget, a.model_tag, a.workers)
                print(json.dumps(res), flush=True)
            except Exception as e:
                print(json.dumps({'key': k, 'error': f'{type(e).__name__}: {e}'[:300]}), flush=True)
