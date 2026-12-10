"""Step C output is reused only for the spec and inventory it was made from."""
import json

import pytest

import viewsmith.run as run


def test_reprepared_inventory_does_not_reuse_step_c(tmp_path, monkeypatch):
    calls = []
    monkeypatch.setattr(run, 'call_identity', lambda server: {'backend': 'fake'})
    monkeypatch.setattr(run, 'propose', lambda *a, **k: calls.append(a[2]) or {'components': [], 'seed': k['seed'],
                                                                               'model_tag': k['model_tag']})
    spec = {'Granularity': 'low'}
    run.step_c('r', spec, {'elements': ['OLD']}, str(tmp_path), 'k', 's', seed=1, model_tag='m')
    run.step_c('r', spec, {'elements': ['OLD']}, str(tmp_path), 'k', 's', seed=1, model_tag='m')  # same inputs: reused
    assert len(calls) == 1
    with pytest.raises(RuntimeError, match='another spec or inventory'):
        run.step_c('r', spec, {'elements': ['NEW']}, str(tmp_path), 'k', 's', seed=1, model_tag='m')
    assert json.load(open(tmp_path / 'k.json'))['inputs']
