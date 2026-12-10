"""Tests of the arrow tidy-up (viewsmith/steps/tidy.py). Run: python -m unittest discover tests"""
import unittest

from viewsmith.rendering.view_tidy import DEP_VERBS, tidy

CLEAN = {'Architectural Styles': 'clean'}
LAYERED = {'Architectural Styles': 'layered'}


def view(*relations):
    els = [{'n': 1, 'name': 'Entities', 'kind': 'component'}, {'n': 2, 'name': 'Use Cases', 'kind': 'component'},
           {'n': 3, 'name': 'Controllers', 'kind': 'component'}]
    return {'elements': els, 'relations': [dict(r) for r in relations]}


def pairs(v):
    return [(r['from'], r['to']) for r in v['relations']]


class DependencyVerbs(unittest.TestCase):
    def test_verbs(self):
        for label in ('uses', 'imports (13 files)', '2. calls', 'depends on', 'reads orders'):
            self.assertTrue(DEP_VERBS.match(label), label)

    def test_other_labels(self):
        for label in ('sends events to', 'publishes', 'notifies', 'returns result', 'HTTP', ''):
            self.assertFalse(DEP_VERBS.match(label), label)


class V8(unittest.TestCase):
    def test_reverses_outward_dependency(self):  # clean: Entities (ring 0) must not use Use Cases (ring 1)
        v, notes = tidy(view({'from': 1, 'to': 2, 'label': 'uses'}), CLEAN)
        self.assertEqual(pairs(v), [(2, 1)])
        self.assertTrue(any(n.startswith('V8') for n in notes))

    def test_keeps_inward_dependency(self):
        v, _ = tidy(view({'from': 3, 'to': 2, 'label': 'calls'}), CLEAN)
        self.assertEqual(pairs(v), [(3, 2)])

    def test_non_dependency_label_left_alone(self):
        v, notes = tidy(view({'from': 1, 'to': 2, 'label': 'sends events to'}), CLEAN)
        self.assertEqual(pairs(v), [(1, 2)])
        self.assertFalse(any(n.startswith('V8') for n in notes))

    def test_code_backed_arrow_left_alone(self):  # the code imports outward: draw what the code does
        r = {'from': 2, 'to': 3, 'label': 'imports (13 files)', 'basis': 'code', 'code_link': True, 'code_dir': True}
        v, notes = tidy(view(r), CLEAN)
        self.assertEqual(pairs(v), [(2, 3)])
        self.assertFalse(any(n.startswith('V8') for n in notes))

    def test_code_link_other_way_does_not_protect(self):  # the code has Use Cases -> Entities: reversing agrees
        r = {'from': 1, 'to': 2, 'label': 'uses', 'code_link': True, 'code_dir': False}
        v, _ = tidy(view(r), CLEAN)
        self.assertEqual(pairs(v), [(2, 1)])

    def test_layered_upper_uses_lower(self):
        els = [{'n': 1, 'name': 'Presentation', 'kind': 'layer'}, {'n': 2, 'name': 'Repository', 'kind': 'layer'}]
        v, _ = tidy({'elements': els, 'relations': [{'from': 2, 'to': 1, 'label': 'uses'}]}, LAYERED)
        self.assertEqual(pairs(v), [(1, 2)])


if __name__ == '__main__':
    unittest.main()
