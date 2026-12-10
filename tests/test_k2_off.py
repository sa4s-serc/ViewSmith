"""K2-Horizon with thinking off: the request starts the answer after an empty, closed think block, and the call
identity records what is actually sent (no thinking budget, no thinking sampling)."""
from viewsmith import llm


def _fake(monkeypatch, model):
    monkeypatch.setattr(llm, 'THINKING', False)
    monkeypatch.setitem(llm._info, 'http://x', {'backend': 'vllm', 'model': model, 'max_model_len': 65536})


def test_k2_off_request(monkeypatch):
    _fake(monkeypatch, 'IFM/K2-Horizon-7B')
    req = llm.build_request('http://x', [{'role': 'user', 'content': 'hi'}], 100, 0.0, 1)
    assert req['messages'][-1] == {'role': 'assistant', 'content': '', 'reasoning_content': ''}
    assert req['continue_final_message'] is True and req['add_generation_prompt'] is False
    assert req['max_tokens'] == 100
    ident = llm.call_identity('http://x')
    assert ident['think_budget'] == 0 and ident['thinking'] is False
    assert ident['sampling'] != llm.THINKING_SAMPLING
    assert ident['reasoning_effort'] == req['chat_template_kwargs']['reasoning_effort']
    assert ident['k2_off'] == 'empty closed think block'


def test_qwen_off_request(monkeypatch):
    _fake(monkeypatch, 'Qwen/Qwen3.5-4B')
    req = llm.build_request('http://x', [{'role': 'user', 'content': 'hi'}], 100, 0.0, 1)
    assert req['chat_template_kwargs'] == {'enable_thinking': False}
    assert req['messages'][-1]['role'] == 'user' and 'continue_final_message' not in req
    ident = llm.call_identity('http://x')
    assert ident['think_budget'] == 0 and 'k2_off' not in ident and ident['reasoning_effort'] is None


def test_caller_sampler_replaces_pipeline_sampler(monkeypatch):
    _fake(monkeypatch, 'Qwen/Qwen3.5-4B')
    msgs = [{'role': 'user', 'content': 'hi'}]
    plain = llm.build_request('http://x', msgs, 100, 0.7, 1, sampling={})
    assert not {'top_k', 'top_p', 'min_p'} & set(plain) and plain['temperature'] == 0.7
    gem = llm.build_request('http://x', msgs, 100, 1.0, 1, sampling={'top_p': 0.95, 'top_k': 40})
    assert gem['top_p'] == 0.95 and gem['top_k'] == 40 and 'min_p' not in gem
    assert llm.build_request('http://x', msgs, 100, 0.0, 1)['min_p'] == 0.05  # the pipeline keeps its own
