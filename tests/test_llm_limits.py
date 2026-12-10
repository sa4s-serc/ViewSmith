"""Token limits with thinking on (viewsmith/llm.py), against a faked vLLM server."""
import unittest
from unittest import mock

from viewsmith import llm

S = 'http://fake-vllm'


def answer(content, finish='stop', reasoning='thinking...'):
    return {'choices': [{'finish_reason': finish, 'message': {'content': content, 'reasoning_content': reasoning}}],
            'usage': {'prompt_tokens': 10, 'completion_tokens': 5}, 'model': 'qwen3.5-4b'}


class Limits(unittest.TestCase):
    def setUp(self):
        llm._info[S] = {'backend': 'vllm', 'model': 'qwen3.5-4b', 'max_model_len': 65536}
        self.sent = []

    def post(self, reply):
        def fake(server, data):
            import json
            self.sent.append(json.loads(data))
            return reply
        return mock.patch.object(llm, '_post', side_effect=fake)

    def test_thinking_adds_budget(self):
        with mock.patch.object(llm, 'THINKING', True), mock.patch.object(llm, 'prompt_tokens', return_value=1000), \
                self.post(answer('{}')):
            llm.ask_with_usage(S, [{'role': 'user', 'content': 'x'}], 1600, 0, None)
        self.assertEqual(self.sent[0]['max_tokens'], 1600 + llm.THINK_BUDGET)

    def test_long_prompt_capped_to_context(self):
        with mock.patch.object(llm, 'THINKING', True), mock.patch.object(llm, 'prompt_tokens', return_value=60000), \
                self.post(answer('{}')):  # a prompt whose bytes cannot rule out an overflow, so it is measured
            _, _, usage, _ = llm.ask_with_usage(S, [{'role': 'user', 'content': 'x' * 60000}], 4000, 0, None)
        self.assertEqual(self.sent[0]['max_tokens'], 65536 - 60000)
        self.assertEqual(usage['max_tokens_capped'], 65536 - 60000)

    def test_unknown_prompt_length_left_alone(self):
        with mock.patch.object(llm, 'THINKING', True), mock.patch.object(llm, 'prompt_tokens', return_value=None), \
                self.post(answer('{}')):
            _, _, usage, _ = llm.ask_with_usage(S, [{'role': 'user', 'content': 'x'}], 4000, 0, None)
        self.assertEqual(self.sent[0]['max_tokens'], 4000 + llm.THINK_BUDGET)
        self.assertNotIn('max_tokens_capped', usage)

    def test_cut_in_thinking(self):
        with mock.patch.object(llm, 'prompt_tokens', return_value=10), self.post(answer('', finish='length')):
            _, fin, usage, _ = llm.ask_with_usage(S, [{'role': 'user', 'content': 'x'}], 100, 0, None)
        self.assertEqual(fin, 'length'); self.assertTrue(usage.get('cut_in_thinking'))

    def test_cut_in_answer_is_not_cut_in_thinking(self):
        with mock.patch.object(llm, 'prompt_tokens', return_value=10), self.post(answer('{"a": [1, ', finish='length')):
            _, _, usage, _ = llm.ask_with_usage(S, [{'role': 'user', 'content': 'x'}], 100, 0, None)
        self.assertNotIn('cut_in_thinking', usage)


if __name__ == '__main__':
    unittest.main()
