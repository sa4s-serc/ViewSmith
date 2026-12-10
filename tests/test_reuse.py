"""Cached and prepared outputs are reused only by the same model asked the same way."""
import json
import os
import tempfile
import unittest
from unittest import mock

from viewsmith import llm
from viewsmith.indexing import fact_extractor
from viewsmith.indexing.run import check_reuse

S = 'http://test-server'


def serve(model, backend='vllm'):
    llm._info[S.rstrip('/')] = {'backend': backend, 'model': model}


class FactCacheKey(unittest.TestCase):
    def key(self, **kw):
        return fact_extractor.cache_key(S, kw.get('tag', 't'), 'a.py', 1, kw.get('body', 'x = 1\n'))

    def test_same_inputs_same_key(self):
        serve('qwen3.5-4b')
        self.assertEqual(self.key(), self.key())

    def test_changes_make_new_keys(self):
        serve('qwen3.5-4b')
        base = self.key()
        self.assertNotEqual(base, self.key(body='x = 2\n'))
        self.assertNotEqual(base, self.key(tag='other'))
        serve('ling-3.0-tiny')
        self.assertNotEqual(base, self.key())  # same tag, another served model
        serve('qwen3.5-4b')
        with mock.patch.object(llm, 'THINK_BUDGET', 8192):
            self.assertEqual(base, self.key())  # thinking off (the default): the budget is not sent, same answer
        with mock.patch.object(llm, 'THINKING', True):
            on = self.key()
            self.assertNotEqual(base, on)  # thinking on is another way of asking
            with mock.patch.object(llm, 'THINK_BUDGET', 8192):
                self.assertNotEqual(on, self.key())
        with mock.patch.object(fact_extractor, 'SYSTEM', fact_extractor.SYSTEM + ' '):
            self.assertNotEqual(base, self.key())


class PreparedReuse(unittest.TestCase):
    def test_check_reuse(self):
        serve('qwen3.5-4b')
        with tempfile.TemporaryDirectory() as out:
            os.makedirs(f'{out}/r')
            json.dump({'model_tag': 'q', 'call_identity': llm.call_identity(S)}, open(f'{out}/r/prepare_meta.json', 'w'))
            check_reuse(out, 'r', 'q', S)  # same: fine
            with self.assertRaises(RuntimeError):
                check_reuse(out, 'r', 'other-tag', S)
            serve('ling-3.0-tiny')
            with self.assertRaises(RuntimeError):
                check_reuse(out, 'r', 'q', S)

    def test_old_meta_without_identity_is_not_reused(self):
        serve('qwen3.5-4b')
        with tempfile.TemporaryDirectory() as out:
            os.makedirs(f'{out}/r')
            json.dump({'model_tag': 'q'}, open(f'{out}/r/prepare_meta.json', 'w'))
            with self.assertRaises(RuntimeError):
                check_reuse(out, 'r', 'q', S)


if __name__ == '__main__':
    unittest.main()
