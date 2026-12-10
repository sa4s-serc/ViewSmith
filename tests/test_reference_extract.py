"""Tests of the reference-graph pipeline (evaluation/reference_graphs/extract.py). Run: python -m unittest discover tests"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image

from evaluation.reference_graphs.extract import to_dot

G = {'key': 'k', 'nodes': [{'id': 'n1', 'label': 'API "v2"', 'kind': 'service', 'group': 'g1'},
                           {'id': 'n2', 'label': 'DB', 'kind': 'database', 'group': None}],
     'groups': [{'id': 'g1', 'label': 'Cloud', 'parent': None}],
     'edges': [{'from': 'n1', 'to': 'n2', 'label': 'reads', 'direction': 'forward'},
               {'from': 'n2', 'to': 'g1', 'label': '', 'direction': 'both'}]}


@unittest.skipUnless(shutil.which('dot'), 'needs Graphviz')
class Extract(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()

    def tearDown(self):
        shutil.rmtree(self.t)

    def test_redrawing_is_valid_dot(self):
        r = subprocess.run(['dot', '-Tjson'], input=to_dot(G), text=True, capture_output=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        e = json.loads(r.stdout)['edges']
        self.assertTrue(any(x.get('lhead') == 'cluster_g1' and x.get('dir') == 'both' for x in e))

    def test_prepare_preview_finalize(self):
        os.makedirs(f'{self.t}/refs')
        Image.new('RGB', (10, 10), 'white').save(f'{self.t}/refs/k.png')
        json.dump({'sample': ['k']}, open(f'{self.t}/s.json', 'w'))
        w = f'{self.t}/work'
        run = lambda *a: subprocess.run([sys.executable, '-m', 'evaluation.reference_graphs.extract', *a],
                                        capture_output=True, text=True)
        self.assertEqual(run('prepare', w, '--sample', f'{self.t}/s.json', '--refs', f'{self.t}/refs').returncode, 0)
        self.assertTrue(os.path.exists(f'{w}/images/k.png') and os.path.exists(f'{w}/VERIFY.md'))
        json.dump(dict(G, edges=G['edges'] + [{'from': 'n1', 'to': 'n9', 'direction': 'forward'}]), open(f'{w}/raw/k.json', 'w'))
        self.assertNotEqual(run('preview', w).returncode, 0)  # an edge to an unknown id is refused
        json.dump(G, open(f'{w}/raw/k.json', 'w'))
        self.assertEqual(run('preview', w).returncode, 0)
        self.assertTrue(os.path.exists(f'{w}/previews/k.png'))
        self.assertNotEqual(run('finalize', w, '--out', f'{self.t}/out').returncode, 0)  # not verified yet
        json.dump(G, open(f'{w}/verified/k.json', 'w'))
        json.dump({'key': 'k', 'unchanged': True, 'changes': []}, open(f'{w}/logs/k.json', 'w'))
        r = run('finalize', w, '--out', f'{self.t}/out')
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertTrue(os.path.exists(f'{self.t}/out/k.json'))


if __name__ == '__main__':
    unittest.main()
