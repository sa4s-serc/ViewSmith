"""What a run was made with, written next to its outputs (<out>/run_manifest.json) by every driver.

The experiment is run once, so each session of a run (a start, or a resume) appends one record: the code (git commit
when there is a git checkout, else the CODE_VERSION file a copy carries, and always a hash of every source file, so
two machines can be shown to run the same code), the machine, Python and tool versions, the model server and the call
identity, the ARCHVIEW_* settings and the command-line arguments. A resume with different code or another call
identity is refused unless asked for, since its outputs could not be put in one table with the first session's.
"""
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
import time

from viewsmith import llm

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CODE_DIRS = ('viewsmith', 'baselines')


def code_hash():
    """sha256 over the source files of the pipeline and the baseline (path + bytes, sorted)."""
    h = hashlib.sha256()
    for d in CODE_DIRS:
        for root, dirs, files in os.walk(os.path.join(ROOT, d)):
            dirs[:] = sorted(x for x in dirs if x != '__pycache__')
            for f in sorted(files):
                if f.endswith(('.py', '.json', '.txt')):
                    p = os.path.join(root, f)
                    h.update(os.path.relpath(p, ROOT).encode() + b'\0' + open(p, 'rb').read() + b'\0')
    return h.hexdigest()


def _run(cmd):
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=60, cwd=ROOT)
        return (r.stdout + r.stderr).strip()
    except (OSError, subprocess.TimeoutExpired):
        return None


def code_version():
    commit = _run(['git', 'rev-parse', 'HEAD']) if os.path.isdir(os.path.join(ROOT, '.git')) else None
    dirty = bool(_run(['git', 'status', '--porcelain', '--', *CODE_DIRS])) if commit else None
    tag = _run(['git', 'describe', '--tags', '--always']) if commit else None
    vf = os.path.join(ROOT, 'CODE_VERSION')
    copied = open(vf, encoding='utf-8').read().strip() if os.path.exists(vf) else None
    return {'commit': commit, 'describe': tag, 'dirty': dirty, 'copied_from': copied, 'sha256': code_hash()}


def environment():
    diag_py = os.environ.get('ARCHVIEW_DIAGRAMS_PYTHON', sys.executable)
    pkgs = {}
    for m in ('scipy', 'numpy', 'PIL'):
        try:
            pkgs[m] = getattr(__import__(m), '__version__', '?')
        except ImportError:
            pkgs[m] = None
    return {
        'host': platform.node(), 'platform': platform.platform(), 'python': sys.version.split()[0],
        'executable': sys.executable, 'packages': pkgs,
        'diagrams': _run([diag_py, '-I', '-c', 'import importlib.metadata as m; print(m.version("diagrams"))']),
        'diagrams_python': diag_py,
        'baseline_python': os.environ.get('ARCHVIEW_BASELINE_PYTHON'),
        'dot': _run(['dot', '-V']) if shutil.which('dot') else None,
        'plantuml': (_run(['plantuml', '-version']) or '').splitlines()[0] if shutil.which('plantuml') else None,
        'gpu': _run(['nvidia-smi', '--query-gpu=name,driver_version,memory.total', '--format=csv,noheader'])
        if shutil.which('nvidia-smi') else None,
        'settings': {k: v for k, v in sorted(os.environ.items()) if k.startswith('ARCHVIEW_')},
    }


def write(out_dir, driver, args, server, allow_change=False):
    """Appends this session's record to <out_dir>/run_manifest.json; refuses a resume with other code or another
    way of asking the model, unless allow_change."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, 'run_manifest.json')
    sessions = json.load(open(path, encoding='utf-8')) if os.path.exists(path) else []
    rec = {'started': time.strftime('%Y-%m-%d %H:%M:%S %z'), 'driver': driver, 'argv': sys.argv,
           'args': {k: v for k, v in vars(args).items()}, 'code': code_version(), 'environment': environment(),
           'server': {'url': server, **llm.server_info(server)}, 'call_identity': llm.call_identity(server)}
    if sessions and not allow_change:
        first = sessions[0]
        if first['code']['sha256'] != rec['code']['sha256']:
            sys.exit(f'{path}: this run was started with other code ({first["code"]}); refusing to mix outputs '
                     f'(--allow-change to override, and say why)')
        if first['call_identity'] != rec['call_identity']:
            sys.exit(f'{path}: this run was started with another call identity ({first["call_identity"]}); '
                     f'refusing to mix outputs (--allow-change to override)')
    sessions.append(rec)
    json.dump(sessions, open(path, 'w', encoding='utf-8'), indent=1, ensure_ascii=False, default=str)
    return rec
