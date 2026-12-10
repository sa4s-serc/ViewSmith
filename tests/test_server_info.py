"""A server that does not answer is never cached as llama.cpp; the served context is part of a vLLM call's identity."""
from unittest import mock

import pytest

from viewsmith import llm


def test_unreachable_server_is_not_cached():
    url = 'http://127.0.0.1:9'  # discard port: nothing listens
    with mock.patch.object(llm, 'ATTEMPTS', 1):
        with pytest.raises(RuntimeError, match='did not answer'):
            llm.server_info(url)
    assert url not in llm._info


def test_served_context_changes_vllm_identity():
    s = 'http://ctx-test'
    llm._info[s] = {'backend': 'vllm', 'model': 'qwen3.5-4b', 'max_model_len': 65536}
    a = llm.call_identity(s)
    llm._info[s] = {'backend': 'vllm', 'model': 'qwen3.5-4b', 'max_model_len': 20000}
    assert a != llm.call_identity(s)
    llm._info[s] = {'backend': 'llamacpp', 'model': None, 'max_model_len': None}
    assert 'max_model_len' not in llm.call_identity(s)  # llama.cpp: no cut, so laptop caches stay valid


def test_thinking_is_off_unless_asked():
    import os
    import subprocess
    import sys
    code = 'from viewsmith import llm; print(llm.THINKING)'
    run = lambda v: subprocess.run([sys.executable, '-c', code], capture_output=True, text=True,
                                   env={**{k: x for k, x in os.environ.items() if k != 'ARCHVIEW_THINKING'},
                                        **({} if v is None else {'ARCHVIEW_THINKING': v})}).stdout.strip()
    assert [run(v) for v in (None, '', 'off', 'typo', 'on')] == ['False', 'False', 'False', 'False', 'True']
