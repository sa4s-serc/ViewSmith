"""The Step 0 baseline's repository summary is reused only by the same model, setting and seed."""
from unittest import mock

import baselines.archview_step0 as s0


def test_summary_not_shared_between_models(tmp_path):
    seen = []
    ident = {'model': 'a'}
    summary = lambda repo, key, server, seed, ctx, **kw: {'summary': ident['model'].upper(), 'chunks_original': 1, 'chunks': 1,
                                                    'adapted': [], 'merge_finish_reason': 'stop', 'calls': 2,
                                                    'seconds': 0, 'prompt_tokens': 0, 'completion_tokens': 0}
    with mock.patch.object(s0, 'call_identity', side_effect=lambda server: dict(ident)), \
            mock.patch.object(s0, 'summarize_repo', side_effect=summary), \
            mock.patch.object(s0, 'context_of', return_value=32768), \
            mock.patch.object(s0, 'prompt_builder', side_effect=lambda v, **k: seen.append(v['summary']) or ('', '')), \
            mock.patch.object(s0, 'ask_with_usage', return_value=('x', 'stop', {'prompt_tokens': 0, 'completion_tokens': 0}, 0)), \
            mock.patch.object(s0, 'code_compiler', return_value=(True, 'out', ['view.png'], 'view.png')):
        s0.run_step0_one('r', {}, str(tmp_path), 'k', 'srv', model_tag='a', seed=1)
        ident['model'] = 'b'
        s0.run_step0_one('r', {}, str(tmp_path), 'k', 'srv', model_tag='b', seed=2)
    assert seen == ['A', 'B']


def test_chunk_too_long_for_vllm_does_not_fit():
    # vLLM refuses to count a prompt longer than its context: prompt_tokens gives None, and the chunk must be halved
    with mock.patch.object(s0, 'prompt_tokens', return_value=None), \
            mock.patch.object(s0, 'build_request', return_value={}), \
            mock.patch.object(s0, 'server_info', return_value={'max_model_len': 65536}):
        assert s0.tokens('http://x', 'a very long chunk') == float('inf')


def test_chunk_summaries_in_parallel_keep_order_and_seeds(tmp_path):
    # many chunks and a merge in rounds: every call keeps its own seed, and the answers keep the chunks' order
    (tmp_path / 'a.py').write_text(' '.join(f'w{i}' for i in range(4000)))
    seen = []

    prompts = []

    def fake(server, msgs, max_out, temp, seed, sampling=None):
        seen.append(seed)
        prompts.append(msgs[0]['content'])
        return f'S{seed}', 'stop', {'prompt_tokens': 1, 'completion_tokens': 1}, 0

    count = lambda server, prompt: len(prompt.split()) * 3  # a small context: the chunk is halved many times
    with mock.patch.object(s0, 'ask_with_usage', side_effect=fake), mock.patch.object(s0, 'tokens', side_effect=count):
        r = s0.summarize_repo(str(tmp_path), 'k', 'http://x', 7, 2600 + s0.PARTIAL_MAX_TOKENS + s0.CONTEXT_MARGIN)
    n = r['chunks']
    assert n > 4
    assert sorted(seen[:n]) == [7 + i + 1 for i in range(n)]  # one call per chunk, each with its chunk's seed
    assert r['calls'] == len(seen) and r['prompt_tokens'] == len(seen)
    merge = next(p for p in prompts if 'S8' in p)  # the first merge gets the summaries in the chunks' order
    pos = [merge.find(f'S{7 + i + 1}') for i in range(n) if f'S{7 + i + 1}' in merge]
    assert len(pos) >= 2 and pos == sorted(pos)


def test_one_word_longer_than_the_context_is_split_by_characters(tmp_path):
    (tmp_path / 'blob.txt').write_text('x' * 30000)  # one 'word' of 30,000 characters (minified or binary text)
    count = lambda server, prompt: len(prompt) // 2  # 2 characters a token
    ctx = 4000 + s0.PARTIAL_MAX_TOKENS + s0.CONTEXT_MARGIN
    with mock.patch.object(s0, 'ask_with_usage', return_value=('S', 'stop', {'prompt_tokens': 1, 'completion_tokens': 1}, 0)), \
            mock.patch.object(s0, 'tokens', side_effect=count), \
            mock.patch.object(s0, 'is_likely_data_file', return_value=False):
        r = s0.summarize_repo(str(tmp_path), 'k', 'http://x', 7, ctx)
    assert r['chunks'] > 1  # split, never sent whole


def test_interrupted_summary_resumes_from_answered_calls(tmp_path):
    # a giant stopped partway: on rerun the answered calls are read back, only the rest are asked, same summary
    (tmp_path / 'r').mkdir()
    (tmp_path / 'r' / 'a.py').write_text(' '.join(f'w{i}' for i in range(4000)))
    calls = str(tmp_path / 'summary_calls.jsonl')
    ctx = 2600 + s0.PARTIAL_MAX_TOKENS + s0.CONTEXT_MARGIN
    count = lambda server, prompt: len(prompt.split()) * 3
    fake = lambda server, msgs, max_out, temp, seed, sampling=None: (f'S{seed}', 'stop', {'prompt_tokens': 2, 'completion_tokens': 1}, 0)
    with mock.patch.object(s0, 'ask_with_usage', side_effect=fake), mock.patch.object(s0, 'tokens', side_effect=count):
        whole = s0.summarize_repo(str(tmp_path / 'r'), 'k', 'http://x', 7, ctx)  # no file: nothing kept
    asked = []

    def dies(server, msgs, max_out, temp, seed, sampling=None):
        if len(asked) == 3:
            raise ConnectionError('server down')
        asked.append(seed)
        return fake(server, msgs, max_out, temp, seed)
    with mock.patch.object(s0, 'ask_with_usage', side_effect=dies), mock.patch.object(s0, 'tokens', side_effect=count), \
            mock.patch.object(s0, 'CHUNK_WORKERS', 1):
        try:
            s0.summarize_repo(str(tmp_path / 'r'), 'k', 'http://x', 7, ctx, calls_path=calls, ident={'m': 'a'})
        except ConnectionError:
            pass
    open(calls, 'a').write('{"h": "cut off by the kil')  # a line half written when the process was killed
    again = []
    with mock.patch.object(s0, 'ask_with_usage', side_effect=lambda *a, **k: again.append(a[4]) or fake(*a, **k)), \
            mock.patch.object(s0, 'tokens', side_effect=count):
        r = s0.summarize_repo(str(tmp_path / 'r'), 'k', 'http://x', 7, ctx, calls_path=calls, ident={'m': 'a'})
    assert r['summary'] == whole['summary'] and r['calls'] == whole['calls']
    assert r['calls_reused'] == 3 and not set(again) & set(asked) and len(again) == whole['calls'] - 3
    assert (r['prompt_tokens'], r['completion_tokens']) == (whole['prompt_tokens'], whole['completion_tokens'])
    other = []  # another model (call identity) reuses nothing
    with mock.patch.object(s0, 'ask_with_usage', side_effect=lambda *a, **k: other.append(1) or fake(*a, **k)), \
            mock.patch.object(s0, 'tokens', side_effect=count):
        s0.summarize_repo(str(tmp_path / 'r'), 'k', 'http://x', 7, ctx, calls_path=calls, ident={'m': 'b'})
    assert len(other) == whole['calls']
