"""Tests of the evaluation sample (evaluation/sample.py). Run: python -m unittest discover tests"""
import random
import unittest
from collections import Counter

from evaluation.sample import best_sample, deviation, iterative_stratification, labels_of


class Sample(unittest.TestCase):
    def setUp(self):
        rng = random.Random(1)
        self.keys = [f'r{i:03d}' for i in range(300)]
        self.specs = {k: {'Concern': 'scheduling' if i % 75 == 0 else  # a rare label: 4 of 300
                                     rng.choice(['general', 'deployment', 'deployment, security', 'control_flow']),
                          'QAs': rng.choice(['maintainability', 'maintainability, security', 'reliability']),
                          'Granularity': rng.choice(['high', 'medium', 'low']),
                          'Architectural Notation': rng.choice(['boxes', 'UML', 'boxes_and_arrows, icons_and_arrows'])}
                      for i, k in enumerate(self.keys)}
        self.sizes = {k: rng.randint(1, 10 ** 7) for k in self.keys}
        self.labels = labels_of(self.keys, self.specs, self.sizes)

    def test_exact_size_and_fixed_by_seed(self):
        a = iterative_stratification(self.labels, 100, 7)
        self.assertEqual(len(a), 100)
        self.assertEqual(a, iterative_stratification(self.labels, 100, 7))

    def test_shares_kept_and_rare_label_present(self):
        s = iterative_stratification(self.labels, 100, 7)
        pop, sub = Counter(l for k in self.keys for l in self.labels[k]), Counter(l for k in s for l in self.labels[k])
        for l in pop:
            self.assertLess(abs(pop[l] / 300 - sub[l] / 100), 0.1, l)  # synthetic labels co-occur rigidly; real data: 0.024
        self.assertGreaterEqual(sub['concern:scheduling'], 1)

    def test_best_sample_no_worse_than_one_draw(self):
        one = iterative_stratification(self.labels, 100, 7)
        best, seed, dev = best_sample(self.labels, 100, 95, 20, 7)
        self.assertTrue(95 <= len(best) <= 100)
        self.assertLessEqual(dev[0], deviation(self.labels, self.keys, one)[0])
        self.assertEqual(best, iterative_stratification(self.labels, len(best), seed))

    def test_size_terciles(self):
        self.assertEqual(Counter(next(l for l in self.labels[k] if l.startswith('size:')) for k in self.keys),
                         {'size:small': 100, 'size:medium': 100, 'size:large': 100})


if __name__ == '__main__':
    unittest.main()
