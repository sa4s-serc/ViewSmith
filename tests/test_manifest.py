"""Every session of a run is recorded; a resume with other code or another call identity is refused."""
import argparse
import json

import pytest

from viewsmith import llm, manifest


def test_sessions_recorded_and_changes_refused(tmp_path, monkeypatch):
    llm._info['http://m'] = {'backend': 'vllm', 'model': 'q', 'max_model_len': 1000}
    args = argparse.Namespace(seed=1)
    manifest.write(str(tmp_path), 'd', args, 'http://m')
    manifest.write(str(tmp_path), 'd', args, 'http://m')  # a resume with the same code: recorded
    rec = json.load(open(tmp_path / 'run_manifest.json'))
    assert len(rec) == 2 and rec[0]['code']['sha256'] == manifest.code_hash()
    monkeypatch.setattr(manifest, 'code_hash', lambda: 'other')
    with pytest.raises(SystemExit, match='other code'):
        manifest.write(str(tmp_path), 'd', args, 'http://m')
    monkeypatch.undo()
    llm._info['http://m'] = {'backend': 'vllm', 'model': 'other-model', 'max_model_len': 1000}
    with pytest.raises(SystemExit, match='call identity'):
        manifest.write(str(tmp_path), 'd', args, 'http://m')
