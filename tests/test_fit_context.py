"""fit_context asks the server for the prompt length only when the prompt's bytes cannot rule out an overflow."""
from viewsmith import llm


def _setup(monkeypatch, calls, count):
    monkeypatch.setitem(llm._info, 'http://x', {'backend': 'vllm', 'model': 'Qwen/Qwen3.5-4B', 'max_model_len': 65536})
    monkeypatch.setattr(llm, 'prompt_tokens', lambda server, req: calls.append(1) or count)


def test_short_prompt_skips_tokenize(monkeypatch):
    calls = []
    _setup(monkeypatch, calls, 10)
    req = {'messages': [{'role': 'user', 'content': 'x' * 6000}], 'max_tokens': 1600}
    assert llm.fit_context('http://x', req) is None and not calls and req['max_tokens'] == 1600


def test_long_prompt_is_measured_and_capped(monkeypatch):
    calls = []
    _setup(monkeypatch, calls, 65000)
    req = {'messages': [{'role': 'user', 'content': 'x' * 200000}], 'max_tokens': 1600}
    assert llm.fit_context('http://x', req) == 536 and calls and req['max_tokens'] == 536


def test_multibyte_counts_bytes(monkeypatch):
    calls = []
    _setup(monkeypatch, calls, 100)
    req = {'messages': [{'role': 'user', 'content': '数' * 22000}], 'max_tokens': 1600}  # 22k chars, 66k bytes: must measure
    llm.fit_context('http://x', req)
    assert calls


def test_k2_prefill_counted_without_it(monkeypatch):
    import io, json
    sent = []

    class R(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *a): return False

    def fake(r, timeout):
        sent.append(json.loads(r.data))
        return R(json.dumps({'count': 1000}).encode())
    monkeypatch.setattr(llm.urllib.request, 'urlopen', fake)
    req = {'model': 'IFM/K2-Horizon-7B', 'messages': [{'role': 'user', 'content': 'x'},
           {'role': 'assistant', 'content': '', 'reasoning_content': ''}],
           'add_generation_prompt': False, 'continue_final_message': True}
    assert llm.prompt_tokens('http://x', req) == 1000 + llm.PREFILL_MARGIN
    assert sent[0]['messages'] == req['messages'][:1] and sent[0]['add_generation_prompt'] is True
    assert 'continue_final_message' not in sent[0]


def test_refused_chat_form_falls_back_to_raw_text(monkeypatch):
    import io, json
    sent = []

    class R(io.BytesIO):
        def __enter__(self): return self
        def __exit__(self, *a): return False

    def fake(r, timeout):
        body = json.loads(r.data)
        sent.append(body)
        if 'messages' in body:
            raise llm.urllib.error.HTTPError(r.full_url, 400, 'missing a thinking field', {}, io.BytesIO(b''))
        return R(json.dumps({'count': 500}).encode())
    monkeypatch.setattr(llm.urllib.request, 'urlopen', fake)
    req = {'model': 'IFM/K2-Horizon-7B', 'messages': [
        {'role': 'user', 'content': 'q'}, {'role': 'assistant', 'content': 'a', 'reasoning_content': 'r'},
        {'role': 'user', 'content': 'q2'}]}
    assert llm.prompt_tokens('http://x', req) == 500 + llm.TEMPLATE_MARGIN * 4
    assert sent[1]['prompt'].split('\n') == ['q', '', '', 'a', 'r', '', 'q2', '', '']
