"""ARCHVIEW_CALL_LOG keeps every request and its full answer, failed calls included."""
import json

import pytest

from viewsmith import llm


def test_call_log(monkeypatch, tmp_path):
    log = tmp_path / 'calls.jsonl'
    monkeypatch.setattr(llm, 'CALL_LOG', str(log))
    monkeypatch.setitem(llm._info, 'http://x', {'backend': 'llamacpp', 'model': 'm', 'max_model_len': None})
    reply = {'choices': [{'finish_reason': 'stop', 'message': {'content': 'hi'}}], 'usage': {'prompt_tokens': 3}}
    monkeypatch.setattr(llm, '_post', lambda server, data: reply)
    assert llm.ask_with_usage('http://x', [{'role': 'user', 'content': 'q'}], 10, 0.0, 1)[0] == 'hi'

    def boom(server, data):
        raise llm.RequestRejected('HTTP 400')
    monkeypatch.setattr(llm, '_post', boom)
    with pytest.raises(llm.RequestRejected):
        llm.ask_with_usage('http://x', [{'role': 'user', 'content': 'q2'}], 10, 0.0, 1)
    recs = [json.loads(line) for line in log.read_text().splitlines()]
    assert recs[0]['request']['messages'][0]['content'] == 'q' and recs[0]['response'] == reply
    assert recs[1]['request']['messages'][0]['content'] == 'q2' and 'HTTP 400' in recs[1]['error']
