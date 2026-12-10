"""Step E's code links reach the prompt in the same order whatever PYTHONHASHSEED is (resolve_imports gives sets)."""
import os
import subprocess
import sys

SNIPPET = '''
import sys
from viewsmith.design.connector import code_links
comps = [{"name": n, "type": "service", "responsibility": "x"} for n in ["Main", "Alpha", "Beta", "Gamma", "Delta"]]
own = {"main.py": 0, "pkg/alpha.py": 1, "pkg/beta.py": 2, "pkg/gamma.py": 3, "pkg/delta.py": 4}
print(list(code_links(sys.argv[1], comps, own, sorted(own))))
'''


def test_link_order_ignores_hash_seed(tmp_path):
    (tmp_path / 'pkg').mkdir()
    (tmp_path / 'main.py').write_text('from pkg import alpha, beta, gamma, delta\n')
    for m in ('alpha', 'beta', 'gamma', 'delta'):
        (tmp_path / 'pkg' / f'{m}.py').write_text('x = 1\n')
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    outs = {subprocess.run([sys.executable, '-c', SNIPPET, str(tmp_path)], capture_output=True, text=True, cwd=root,
                           env={**os.environ, 'PYTHONHASHSEED': s}).stdout for s in ('0', '1', '2', '3')}
    assert len(outs) == 1 and 'imports' in outs.pop()
