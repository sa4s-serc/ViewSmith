"""Tests of the structural evaluation (evaluation/graph_metrics/structural.py). Run: python -m unittest discover tests"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from evaluation.graph_metrics import drawn

try:
    drawn.diagrams_python()
    HAVE = shutil.which('dot') is not None
except RuntimeError:
    HAVE = False

CODE = '''from diagrams import Diagram, Node
with Diagram("v", filename="view", show=False):
    Node("API") >> Node("DB")
'''


@unittest.skipUnless(HAVE, 'needs Graphviz and a Python with diagrams')
class Structural(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.mkdtemp()
        self.keys = ['k1', 'k2']
        json.dump({'sample': self.keys}, open(f'{self.t}/sample.json', 'w'))
        os.makedirs(f'{self.t}/refs'); os.makedirs(f'{self.t}/specs')
        for k in self.keys:
            json.dump({'nodes': [{'id': 'a', 'label': 'API'}, {'id': 'b', 'label': 'Database'}], 'groups': [],
                       'edges': [{'from': 'a', 'to': 'b', 'direction': 'forward'}]}, open(f'{self.t}/refs/{k}.json', 'w'))
            json.dump({'Repository Name': k}, open(f'{self.t}/specs/{k}.json', 'w'))
            os.makedirs(f'{self.t}/slm/{k}'); os.makedirs(f'{self.t}/base/{k}')
            open(f'{self.t}/slm/{k}/view.py', 'w').write(CODE)
            open(f'{self.t}/slm/{k}/view.png', 'wb').write(b'png')
        open(f'{self.t}/base/k1/attempt_2.py', 'w').write(CODE)
        json.dump({'success': True, 'image': 'view.png', 'attempts_used': 2}, open(f'{self.t}/base/k1/step0_meta.json', 'w'))
        json.dump({'success': False, 'image': None, 'attempts_used': 3}, open(f'{self.t}/base/k2/step0_meta.json', 'w'))
        self.out = f'{self.t}/structural'

    def tearDown(self):
        shutil.rmtree(self.t)

    def run_(self, *args):
        r = subprocess.run([sys.executable, '-m', 'evaluation.graph_metrics.structural', *args], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        return r

    def test_build_and_score(self):
        common = ['--refs', f'{self.t}/refs', '--specs', f'{self.t}/specs', '--sample', f'{self.t}/sample.json']
        self.run_('build', self.out, *common, '--system', f'S=slm:{self.t}/slm')
        self.run_('build', self.out, '--add', *common, '--system', f'B=baseline:{self.t}/base')  # finished later
        key = json.load(open(self.out + '_key/key.json'))
        self.assertEqual(sorted(key['cases']), ['case0001', 'case0002', 'case0003'])
        self.assertEqual(len(key['cases']), 3)
        self.assertEqual([(f['system'], f['repo']) for f in key['failed']], [('B', 'k2')])
        self.assertFalse(os.path.exists(f'{self.out}/key.json'))
        for cid, c in key['cases'].items():  # a perfect aligner: API = API, DB = Database
            inv = {v: i for i, v in c['pred_ids'].items()}
            json.dump({'reference_node_coverage': [{'gt_node': 'r1', 'covered': True, 'covering_predicted_nodes': [inv['API']]},
                                                   {'gt_node': 'r2', 'covered': True, 'covering_predicted_nodes': [inv['DB']]}],
                       'predicted_node_grounding': [{'predicted_node': inv['API'], 'grounded': True, 'reference_nodes': ['r1']},
                                                    {'predicted_node': inv['DB'], 'grounded': True, 'reference_nodes': ['r2']}],
                       'matched_pairs': [{'gt_node': 'r1', 'predicted_nodes': [inv['API']], 'is_boundary_correct': True},
                                         {'gt_node': 'r2', 'predicted_nodes': [inv['DB']], 'is_boundary_correct': True}]},
                      open(f'{self.out}/answers/{cid}.json', 'w'))
        self.run_('score', self.out, '--pair', 'S,B', '--resamples', '1000')
        s = json.load(open(self.out + '_key/summary.json'))
        main = s['main_all_views_failed_0']['edge_f1'][0]
        self.assertEqual((main['n'], main['mean_a'], main['mean_b']), (2, 1.0, 0.5))  # the failed view scores 0
        sec = s['secondary_valid_views_only']['edge_f1'][0]
        self.assertEqual((sec['n'], sec['mean_diff']), (1, 0.0))
        self.assertEqual(s['means']['B']['valid_views'], 1)
        self.assertEqual(s['means']['B']['valid_views_only']['edge_f1'], 1.0)  # the failed view is not in it
        self.assertEqual(s['means']['B']['all_views_failed_0']['edge_f1'], 0.5)

    def test_released_outputs(self):  # ArchView's released views: images/<key>.png and scripts/<key>.py
        os.makedirs(f'{self.t}/rel/images'); os.makedirs(f'{self.t}/rel/scripts')
        open(f'{self.t}/rel/scripts/k1.py', 'w').write(CODE)
        open(f'{self.t}/rel/images/k1.png', 'wb').write(b'png')
        open(f'{self.t}/rel/scripts/k2.py', 'w').write(CODE)  # code released but no image: failed
        self.run_('build', self.out, '--refs', f'{self.t}/refs', '--specs', f'{self.t}/specs', '--sample',
                  f'{self.t}/sample.json', '--system', f'R=released:{self.t}/rel')
        key = json.load(open(self.out + '_key/key.json'))
        self.assertEqual([(c['system'], c['repo']) for c in key['cases'].values()], [('R', 'k1')])
        self.assertEqual(sorted(key['cases']['case0001']['pred_ids'].values()), ['API', 'DB'])
        self.assertEqual([(f['system'], f['repo']) for f in key['failed']], [('R', 'k2')])

    def test_refresh_redone_runs(self):  # a run that failed (no step0_meta.json) is redone; only it is read again
        common = ['--refs', f'{self.t}/refs', '--specs', f'{self.t}/specs', '--sample', f'{self.t}/sample.json']
        os.rename(f'{self.t}/base/k1/step0_meta.json', f'{self.t}/meta_k1.json')
        self.run_('build', self.out, *common, '--system', f'S=slm:{self.t}/slm', '--system', f'B=baseline:{self.t}/base')
        key = json.load(open(self.out + '_key/key.json'))
        self.assertEqual(len(key['cases']), 2)
        self.assertEqual(sorted((f['repo'], f['reason'][:18]) for f in key['failed']),
                         [('k1', 'no step0_meta.json'), ('k2', 'no image (no attem')])
        os.rename(f'{self.t}/meta_k1.json', f'{self.t}/base/k1/step0_meta.json')  # the redone run drew
        json.dump({'success': True, 'image': 'view.png', 'attempts_used': 2}, open(f'{self.t}/base/k2/step0_meta.json', 'w'))
        self.run_('build', self.out, '--refresh', *common, '--system', f'B=baseline:{self.t}/base')
        new = json.load(open(self.out + '_key/key.json'))
        self.assertEqual({c: v for c, v in new['cases'].items() if c in key['cases']}, key['cases'])  # kept as they were
        self.assertEqual([(c['system'], c['repo']) for i, c in new['cases'].items() if i not in key['cases']], [('B', 'k1')])
        self.assertEqual([(f['system'], f['repo']) for f in new['failed']], [('B', 'k2')])  # its failure is not re-read
        r = subprocess.run([sys.executable, '-m', 'evaluation.graph_metrics.structural', 'build', self.out, '--refresh',
                            *common, '--system', f'B=baseline:{self.t}/slm'], capture_output=True, text=True)
        self.assertIn('same kind and folder', r.stderr)

    def test_missing_reference_refused(self):
        os.remove(f'{self.t}/refs/k2.json')
        r = subprocess.run([sys.executable, '-m', 'evaluation.graph_metrics.structural', 'build', self.out, '--refs',
                            f'{self.t}/refs', '--sample', f'{self.t}/sample.json', '--system', f'S=slm:{self.t}/slm'],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('no reference graph', r.stderr)


if __name__ == '__main__':
    unittest.main()
