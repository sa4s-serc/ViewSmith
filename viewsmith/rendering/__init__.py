"""Step G: draw the view model. Code only, no model.

UML notation -> plantuml.py; every other notation -> icons.py (the mingrammer `diagrams` library). Each renderer is
run as its own process on <view.json> <spec.json> <out_basename>.
"""
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def renderer(spec):
    return 'plantuml' if 'uml' in spec.get('Architectural Notation', '').lower() else 'icons'


def draw(view_path, spec_path, base, which):
    r = subprocess.run([sys.executable, '-I', os.path.join(HERE, which + '.py'), view_path, spec_path, base],
                       capture_output=True, text=True, env=os.environ)
    return r.returncode == 0, (r.stdout.strip().splitlines() or [''])[-1]


def check_tools():
    """Stops before any model call when Step G could not draw: Graphviz `dot`, `plantuml`, and a Python where the
    `diagrams` library imports in isolated mode (ARCHVIEW_DIAGRAMS_PYTHON, default this interpreter). Without this
    check a missing library left every icon view unrendered and the run still finished."""
    py = os.environ.get('ARCHVIEW_DIAGRAMS_PYTHON', sys.executable)
    missing = [t for t in ('dot', 'plantuml') if not shutil.which(t)]
    if subprocess.run([py, '-I', '-c', 'import diagrams'], capture_output=True).returncode != 0:
        missing.append(f'the diagrams library in {py} (set ARCHVIEW_DIAGRAMS_PYTHON to a Python that has it)')
    if missing:
        raise SystemExit('Step G cannot draw; missing: ' + '; '.join(missing))
