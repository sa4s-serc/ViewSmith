"""The order the file system lists a folder in must not change any output. Run: python -m unittest discover tests"""
import os
import tempfile
import unittest
from unittest import mock

from viewsmith.indexing import file_selector
from viewsmith.indexing.config_facts import collect
from viewsmith.repo import doc_texts

FILES = {'README.md': '# Shop\n', 'docs/b.md': '# B\n', 'docs/a.md': '# A\n',
         'src/zeta.py': 'import alpha\n', 'src/alpha.py': 'x = 1\n', 'src/mid.py': 'y = 2\n',
         'deploy/b/compose.yml': 'services:\n  web:\n    image: nginx\n', 'deploy/a/compose.yml': 'services:\n  db:\n    image: postgres\n'}
_walk = os.walk


def reversed_walk(top, *args, **kw):  # a file system that lists every folder backwards
    for root, dirs, files in _walk(top, *args, **kw):
        dirs.reverse(); files.reverse()
        yield root, dirs, files


class WalkOrder(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        for rel, text in FILES.items():
            p = os.path.join(self.tmp.name, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, 'w').write(text)

    def tearDown(self):
        self.tmp.cleanup()

    def outputs(self):
        r = self.tmp.name
        return (file_selector.select(r, 3), list(doc_texts(r)),
                [(e['names'], e['files']) for e in collect(r).elements.values()])

    def test_same_outputs_in_either_order(self):
        plain = self.outputs()
        with mock.patch('os.walk', reversed_walk):
            self.assertEqual(self.outputs(), plain)


if __name__ == '__main__':
    unittest.main()
