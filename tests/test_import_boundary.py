"""Module imports resolve to whole path components only."""
from viewsmith.repo import resolve_imports


def test_stdlib_names_do_not_match_file_suffixes(tmp_path):
    files = {'app/main.py': 'import re\nimport os\nimport io\nfrom flask import Flask\nimport store.core\n',
             'store/core.py': '', 'app/pos.py': '', 'app/audio.py': '', 'app/myflask.py': '',
             'src/com/x/Svc.java': 'import com.x.Repo;\nimport com.xa.Other;\n', 'src/com/x/Repo.java': '',
             'src/com/xxa/Other.java': ''}
    for f, t in files.items():
        (tmp_path / f).parent.mkdir(parents=True, exist_ok=True)
        (tmp_path / f).write_text(t)
    out = resolve_imports(str(tmp_path), sorted(files), {})
    assert out['app/main.py'] == {'store/core.py'}
    assert out['src/com/x/Svc.java'] == {'src/com/x/Repo.java'}
