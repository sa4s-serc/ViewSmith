"""A passing failure (HTTP error, timeout) is never cached as an answer; a chunk that cannot be answered is."""
import json
import urllib.error

import viewsmith.indexing.fact_extractor as fx

FACT = {'elements': [{'name': 'Api', 'kind': 'service', 'line': 1}], 'relations': []}


def body(n=40):
    return '\n'.join(f'{i}: line {i}' for i in range(1, n + 1))


def test_passing_error_in_a_half_is_retried(tmp_path, monkeypatch):
    monkeypatch.setattr(fx, 'call_identity', lambda s: {'backend': 'fake'})
    state = {'healthy': False}

    def ask(server, rel, b):
        if b.startswith('1:') and b.count('\n') > 30:
            raise fx.TooLong(1.0, {})                       # whole chunk: cut off, so it is split
        if not b.startswith('1:') and not state['healthy']:
            raise urllib.error.HTTPError('u', 503, 'busy', {}, None)  # second half: server busy
        return FACT, 1.0, 10, 5
    monkeypatch.setattr(fx, 'ask', ask)
    (tmp_path / 'cache').mkdir()
    rec = fx.one_call('s', 't', str(tmp_path), 'a.py', 1, body())
    assert rec['error'] and rec['passing']
    state['healthy'] = True
    rec = fx.one_call('s', 't', str(tmp_path), 'a.py', 1, body())
    assert rec['error'] is None and len(rec['facts']['elements']) == 2 and not rec['partial_errors']


def test_lasting_failure_is_kept(tmp_path, monkeypatch):
    monkeypatch.setattr(fx, 'call_identity', lambda s: {'backend': 'fake'})
    monkeypatch.setattr(fx, 'ask', lambda *a: (_ for _ in ()).throw(json.JSONDecodeError('x', 'y', 0)))
    (tmp_path / 'cache').mkdir()
    rec = fx.one_call('s', 't', str(tmp_path), 'a.py', 1, body(5))
    assert rec['error'] and rec['passing'] is False


def test_cut_off_call_tokens_are_counted(monkeypatch):
    def ask(server, rel, b):
        if b.count('\n') > 30:
            raise fx.TooLong(2.0, {'prompt_tokens': 5000, 'completion_tokens': 1600})
        return FACT, 1.0, 10, 5
    monkeypatch.setattr(fx, 'ask', ask)
    _, dt, pt, ct, splits, _ = fx.ask_split('s', 'a.py', body())
    assert (pt, ct, splits) == (5000 + 20, 1600 + 10, 1)
