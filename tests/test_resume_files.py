"""Files a resume trusts are written atomically; a truncated extraction cache file is asked again, not fatal."""
import json
import os

import pytest

from viewsmith import jsonio
from viewsmith.indexing import fact_extractor as fx


def test_dump_is_whole_or_nothing(tmp_path):
    p = tmp_path / 'x.json'
    jsonio.dump({'a': 1}, str(p))
    with pytest.raises(TypeError):
        jsonio.dump({'a': object()}, str(p))  # fails mid-write
    assert json.loads(p.read_text()) == {'a': 1} and os.listdir(tmp_path) == ['x.json']


def test_truncated_cache_is_asked_again(tmp_path, monkeypatch):
    (tmp_path / 'cache').mkdir()
    monkeypatch.setattr(fx, 'cache_key', lambda *a: 'k')
    (tmp_path / 'cache' / 'k.json').write_text('{"file": "a.py", "fac')  # killed mid-write
    monkeypatch.setattr(fx, 'ask_split', lambda server, rel, body: ({'elements': [], 'relations': []}, 0, 1, 1, 0, []))
    rec = fx.one_call('s', 't', str(tmp_path), 'a.py', 1, 'body')
    assert rec['error'] is None and json.loads((tmp_path / 'cache' / 'k.json').read_text())['error'] is None
