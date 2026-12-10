"""Checks that everything the experiment needs is in place, before any model call. Prints one line per check and
exits non-zero if any required check fails.

  python -m viewsmith.doctor [--server URL] [--repos data/repos_clean] [--specs data/specs]

What it checks:
  python      this interpreter's version and the evaluation packages (scipy, numpy, Pillow; pytest for the tests)
  renderer    Graphviz `dot`, `plantuml` (and Java), and the `diagrams` library in ARCHVIEW_DIAGRAMS_PYTHON (default:
              this interpreter) at the pinned version, with every icon class of rendering/icon_index.json importable
              (a different `diagrams` release renames or drops icons, and a view naming one would fail to draw)
  data        the split file, repos and specs folders; every split key has both; the withheld spec fields are absent
  thinking    ARCHVIEW_THINKING as the pipeline reads it (the experiment runs with it off)
  server      (with --server) the model server answers /v1/models; backend, served model and context
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys

from viewsmith import llm
from viewsmith.guard import SPLIT
from viewsmith.indexing.run import WITHHELD

HERE = os.path.dirname(os.path.abspath(__file__))
PLANTUML_VERSION = '1.2026.9'  # the release the views were developed and judged with (default theme differs by release)
DIAGRAMS_VERSION = '0.24.4'  # the release rendering/icon_index.json was built from (rendering/build_icon_index.py)
PY_MIN = (3, 9)
AUDIT = os.path.join(HERE, '..', 'dataset', 'dataset_audit.json')
EVAL_PACKAGES = ('scipy', 'numpy', 'PIL', 'pytest')

ICON_CHECK = r'''
import importlib, importlib.metadata as md, json, sys
idx = json.load(open(sys.argv[1]))
bad = []
for e in idx:
    try:
        getattr(importlib.import_module(e['module']), e['cls'])
    except Exception:
        bad.append(e['module'] + '.' + e['cls'])
print(json.dumps({'version': md.version('diagrams'), 'icons': len(idx), 'missing': bad[:5], 'n_missing': len(bad)}))
'''


def tool_version(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as e:
        return None, str(e)
    out = (r.stdout + r.stderr).strip().splitlines()
    return r.returncode, out[0] if out else ''


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--server', help='also check this model server (e.g. http://127.0.0.1:8091)')
    ap.add_argument('--repos', default='data/repos_clean')
    ap.add_argument('--specs', default='data/specs')
    ap.add_argument('--keys', help='file of keys: check only these repos and specs (a smoke test on a few repos; '
                                   'the experiment checks the whole split)')
    a = ap.parse_args()
    fails = []

    def report(ok, what, detail='', required=True):
        print(f'{"ok  " if ok else ("FAIL" if required else "warn")}  {what:28s} {detail}')
        if not ok and required:
            fails.append(what)

    # python
    report(sys.version_info[:2] >= PY_MIN, 'python', f'{sys.executable} {sys.version.split()[0]}')
    for m in EVAL_PACKAGES:
        try:
            mod = __import__(m)
            report(True, f'package {m}', getattr(mod, '__version__', ''))
        except ImportError:
            report(False, f'package {m}', 'missing (pip install -r requirements.txt)')

    # renderer
    for t, cmd in (('dot', ['dot', '-V']), ('plantuml', ['plantuml', '-version']), ('java', ['java', '-version'])):
        path = shutil.which(t)
        code, ver = tool_version(cmd) if path else (None, 'not on PATH')
        report(bool(path) and code == 0, f'tool {t}', f'{path or ""} {ver}'.strip())
        if t == 'plantuml' and path and code == 0:
            report(PLANTUML_VERSION in ver, 'plantuml version', f'{ver} (pinned {PLANTUML_VERSION}; tools/bin/plantuml)')
    py = os.environ.get('ARCHVIEW_DIAGRAMS_PYTHON', sys.executable)
    r = subprocess.run([py, '-I', '-c', ICON_CHECK, os.path.join(HERE, 'render', 'icon_index.json')],
                       capture_output=True, text=True)
    if r.returncode:
        report(False, 'diagrams library', f'{py}: {(r.stderr.strip().splitlines() or ["?"])[-1]} '
                                          f'(set ARCHVIEW_DIAGRAMS_PYTHON or pip install diagrams=={DIAGRAMS_VERSION})')
    else:
        d = json.loads(r.stdout)
        report(d['version'] == DIAGRAMS_VERSION, 'diagrams version', f'{d["version"]} in {py} (pinned {DIAGRAMS_VERSION})')
        report(d['n_missing'] == 0, 'diagrams icons', f'{d["icons"] - d["n_missing"]}/{d["icons"]} importable'
                                                      + (f', missing e.g. {d["missing"]}' if d['n_missing'] else ''))

    # the baseline's code-running environment (CodeToDiagram's venv): what its generated code imports, and the
    # PlantUML web service the `plantuml` package renders through (as in the original). Without these every baseline
    # attempt would fail and look like the model's fault.
    bpy = os.environ.get('ARCHVIEW_BASELINE_PYTHON')
    if bpy:
        r = subprocess.run([bpy, '-I', '-c', 'import importlib.metadata as m, diagrams, graphviz, plantuml; '
                            'print(*(m.version(p) for p in ("diagrams", "graphviz", "plantuml")))'],
                           capture_output=True, text=True)
        report(r.returncode == 0, 'baseline python', f'{bpy}: ' + (r.stdout.strip() and
               'diagrams %s, graphviz %s, plantuml %s' % tuple(r.stdout.split()) or
               (r.stderr.strip().splitlines() or ['?'])[-1]))
        probe = ('from plantuml import PlantUML; p = PlantUML(url="http://www.plantuml.com/plantuml/img/"); '
                 'b = p.processes("@startuml\\nA -> B\\n@enduml"); print(b[:4] == bytes([137, 80, 78, 71]))')
        r = subprocess.run([bpy, '-I', '-c', probe], capture_output=True, text=True, timeout=120)
        report(r.stdout.strip() == 'True', 'plantuml.com', 'renders through the baseline\'s plantuml package'
               if r.stdout.strip() == 'True' else f'fails: {(r.stderr.strip().splitlines() or [r.stdout.strip()])[-1]}')
    else:
        report(True, 'baseline python', 'ARCHVIEW_BASELINE_PYTHON not set (only needed for the baseline)', required=False)

    # data
    if os.path.exists(SPLIT):
        sp = json.load(open(SPLIT, encoding='utf-8'))
        keys = sp['dev']['all'] + sp['test']['all']
        report(True, 'split', f'{len(sp["dev"]["all"])} dev + {len(sp["test"]["all"])} test')
        if a.keys:
            keys = open(a.keys, encoding='utf-8').read().split()
            print(f'      (checking only the {len(keys)} keys in {a.keys}, not the whole split)')
        no_repo = [k for k in keys if not os.path.isdir(os.path.join(a.repos, k))]
        no_spec = [k for k in keys if not os.path.isfile(os.path.join(a.specs, f'{k}.json'))]
        excluded = set(re.findall(r'"key":\s*"([^"]+)"[^{}]*"reason"', open(AUDIT, encoding='utf-8').read())) \
            if os.path.exists(AUDIT) else set()
        unexplained = [k for k in no_repo if k not in excluded]  # documented: deleted on GitHub, no archive or fork
        report(not unexplained, 'repos', f'{len(keys) - len(no_repo)}/{len(keys)} in {a.repos}; '
                                         f'{len(no_repo) - len(unexplained)} documented exclusions (dataset_audit.json)'
                                         + (f'; missing without a reason: {unexplained[:5]}' if unexplained else ''))
        orphan = [k for k in keys if k not in no_repo and k in no_spec]  # a repo that would be run has no spec
        report(not orphan, 'specs', f'{len(keys) - len(no_spec)}/{len(keys)} in {a.specs}'
                                    + (f', repos without a spec: {orphan[:5]}' if orphan else ', one per present repo'))
        leaked = [k for k in keys if k not in no_spec
                  and set(json.load(open(os.path.join(a.specs, f'{k}.json'), encoding='utf-8'))) & set(WITHHELD)]
        report(not leaked, 'withheld spec fields', 'absent' if not leaked else f'present in {leaked[:3]} (dropped at prepare)',
               required=False)
    else:
        report(False, 'split', f'{SPLIT} missing')

    # thinking
    report(not llm.THINKING, 'thinking', f'ARCHVIEW_THINKING={os.environ.get("ARCHVIEW_THINKING")!r} -> '
                                         f'{"on" if llm.THINKING else "off"} (the experiment: off)')

    # server
    if a.server:
        try:
            info = llm.server_info(a.server)
            report(True, 'model server', f'{a.server}: {info}')
            ident = llm.call_identity(a.server)
            report(ident['thinking'] in (False, 'server setting'), 'server call identity', json.dumps(ident))
            if info['backend'] == 'llamacpp':
                print('      (llama.cpp: thinking is the server\'s --reasoning flag; start it with --reasoning off)')
        except RuntimeError as e:
            report(False, 'model server', str(e))

    print(f'\n{len(fails)} required checks failed' + (f': {fails}' if fails else ''))
    sys.exit(1 if fails else 0)


if __name__ == '__main__':
    main()
