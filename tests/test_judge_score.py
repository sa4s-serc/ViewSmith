"""Tests of the judge's scorer (evaluation/judge/score.py). Run: python -m unittest discover tests"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

from evaluation.judge.score import holm, rank_biserial, weighted_kappa

R = {2: 'Meets Expectations', 1: 'Partially Meets Expectations', 0: 'Does Not Meet Expectations'}


class Helpers(unittest.TestCase):
    def test_holm(self):
        self.assertEqual(holm([0.01, 0.04, 0.03]), [0.03, 0.06, 0.06])

    def test_rank_biserial_as_archview(self):  # their formula: zeros out, ranks of |d|, (pos - neg) / (pos + neg)
        self.assertEqual(rank_biserial([0, 1, 2, -1]), (4.5 - 1.5) / 6)  # ranks 1.5, 3, 1.5
        self.assertEqual(rank_biserial([0, 0]), 0.0)

    def test_kappa(self):
        self.assertEqual(weighted_kappa([0, 1, 2, 2], [0, 1, 2, 2], [0, 1, 2]), 1.0)
        self.assertLess(weighted_kappa([0, 2, 0, 2], [2, 0, 2, 0], [0, 1, 2]), 0)


class Scoring(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.b = os.path.join(self.tmp, 'batch')
        kd = self.b + '_key'
        os.makedirs(kd)
        key, missing, n = {}, [], 0
        for r in range(30):
            for s, pts in (('slm', [2, 2, 1]), ('base', [1, 0, 1])):
                if s == 'base' and r < 3:
                    missing.append({'system': s, 'repo': f'r{r}', 'reason': 'no image'})
                    continue
                n += 1
                c = f'case{n:04d}'
                key[c] = {'system': s, 'repo': f'r{r}'}
                self.judge(c, pts)
        n += 1
        key[f'case{n:04d}'] = {'system': 'slm', 'repo': 'r5', 'repeat_of': 'case0011'}  # rated differently: not scored
        self.judge(f'case{n:04d}', [0, 0, 0])
        json.dump(key, open(f'{kd}/key.json', 'w'))
        json.dump(missing, open(f'{kd}/missing.json', 'w'))

    def judge(self, case, pts):
        os.makedirs(f'{self.b}/cases/{case}')
        json.dump({c: {'rating': R[p], 'justification': ''} for c, p in zip(('Clarity', 'Completeness', 'Consistency'), pts)},
                  open(f'{self.b}/cases/{case}/judgement.json', 'w'))

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_main_secondary_and_consistency(self):
        r = subprocess.run([sys.executable, '-m', 'evaluation.judge.score', self.b, '--pair', 'slm,base',
                            '--resamples', '2000'], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)
        s = json.load(open(self.b + '_key/summary.json'))
        self.assertEqual(s['means']['slm']['llm_quality_total_6'], 5.0)  # the repeat's 0s are not scored
        self.assertEqual(s['means']['base']['views_scored_0'], 3)  # missing views score 0
        t = s['main']['pairs'][0]
        self.assertEqual((t['a_better'], t['ties']), (30, 0))
        self.assertLess(t['p'], 0.01)
        self.assertEqual(t['rank_biserial'], 1.0)
        self.assertEqual(s['judge_consistency']['repeats'], 1)
        self.assertEqual(s['judge_consistency']['total']['exact_agreement'], 0.0)
        self.assertIn('Clarity', s['secondary_per_criterion'])

    def test_unjudged_case_stops(self):
        os.remove(f'{self.b}/cases/case0001/judgement.json')
        r = subprocess.run([sys.executable, '-m', 'evaluation.judge.score', self.b, '--pair', 'slm,base'],
                           capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0)
        self.assertIn('re-judge', r.stderr)


if __name__ == '__main__':
    unittest.main()
