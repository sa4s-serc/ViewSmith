"""Fact extraction: chunking of long lines and tolerance of failed pieces (viewsmith/prepare/fact_extractor.py)."""
import json
import unittest
from unittest import mock

from viewsmith.indexing import fact_extractor as fx


class Chunks(unittest.TestCase):
    def test_short_lines_unchanged_numbering(self):
        out = fx.chunks('a\nb\n\nc\n')
        self.assertEqual(out, [(1, '1: a\n2: b\n3: \n4: c')])

    def test_long_line_cut_into_numbered_pieces(self):
        text = 'x = 1\n' + 'y' * (fx.CHUNK_CHARS * 2) + '\nz = 3\n'
        out = fx.chunks(text)
        self.assertTrue(all(len(b) <= fx.CHUNK_CHARS + fx.LINE_CHARS + 16 for _, b in out))
        body = '\n'.join(b for _, b in out)
        self.assertEqual(body.count('y'), fx.CHUNK_CHARS * 2)  # nothing lost
        self.assertTrue(all(l.startswith(('1: ', '2: ', '3: ')) for l in body.splitlines()))
        self.assertEqual(out[0][0], 1)
        self.assertTrue(all(s == 2 for s, _ in out[1:-1]))


class Tolerance(unittest.TestCase):
    BODY = '\n'.join(f'{i}: line {i}' for i in range(1, 41))

    def test_good_half_kept_when_other_fails(self):
        def ask(server, rel, body):
            if body.startswith('1: '):
                if len(body.splitlines()) == 40:
                    raise json.JSONDecodeError('bad', '', 0)
                return {'elements': [{'name': 'Api', 'kind': 'service', 'line': 1}], 'relations': []}, 1.0, 10, 5
            raise fx.RequestRejected('HTTP 400')  # the server refused it: lasting, so the good half is kept
        with mock.patch.object(fx, 'ask', side_effect=ask):
            facts, dt, pt, ct, splits, errors = fx.ask_split('s', 'a.py', self.BODY)
        self.assertEqual([e['name'] for e in facts['elements']], ['Api'])
        self.assertEqual(len(errors), 1); self.assertIn('HTTP 400', errors[0])

    def test_all_pieces_fail_raises(self):
        with mock.patch.object(fx, 'ask', side_effect=json.JSONDecodeError('bad', '', 0)):
            with self.assertRaises(Exception):
                fx.ask_split('s', 'a.py', self.BODY)


if __name__ == '__main__':
    unittest.main()
