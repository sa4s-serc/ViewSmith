"""The environment check fails when the icon renderer's library is missing."""
import os
import subprocess
import sys


def test_doctor_fails_without_diagrams():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    r = subprocess.run([sys.executable, '-m', 'viewsmith.doctor'], cwd=root, capture_output=True, text=True,
                       env={**os.environ, 'ARCHVIEW_DIAGRAMS_PYTHON': '/usr/bin/false'}, timeout=300)
    assert r.returncode == 1 and 'FAIL  diagrams library' in r.stdout
