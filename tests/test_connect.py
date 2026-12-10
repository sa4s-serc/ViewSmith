"""Tests of the view built from the model's connections (viewsmith/steps/connect.build_view)."""
import unittest

from viewsmith.design.connector import build_view

COMPS = [{'name': 'Controller', 'type': 'component'}, {'name': 'Service', 'type': 'component'}]
CONNS = [{'from': 'Controller', 'to': 'Service', 'label': 'calls', 'basis': 'code'},
         {'from': 'Service', 'to': 'Controller', 'label': 'returns view data', 'basis': 'docs'}]
LINKS = {(0, 1, 'imports'): 4}  # the code: Controller imports Service


def arrows(v):
    return [(r['from'], r['to'], r.get('both', False)) for r in v['relations']]


class ReverseArrows(unittest.TestCase):
    def test_uni_keeps_both_arrows(self):
        v = build_view(COMPS, CONNS, LINKS, {'Connectors Direction': 'uni'}, False)
        self.assertEqual(arrows(v), [(1, 2, False), (2, 1, False)])

    def test_bi_merges_into_one_two_headed_arrow(self):
        v = build_view(COMPS, CONNS, LINKS, {'Connectors Direction': 'bi'}, False)
        self.assertEqual(arrows(v), [(1, 2, True)])

    def test_mixed_uni_bi_merges_reverse_pair(self):
        v = build_view(COMPS, CONNS, LINKS, {'Connectors Direction': 'uni, bi'}, False)
        self.assertEqual(arrows(v), [(1, 2, True)])

    def test_code_direction(self):
        v = build_view(COMPS, CONNS, LINKS, {'Connectors Direction': 'uni'}, False)
        fwd, rev = v['relations']
        self.assertTrue(fwd['code_link'] and fwd['code_dir'])
        self.assertTrue(rev['code_link']); self.assertFalse(rev['code_dir'])

    def test_duplicate_dropped(self):
        v = build_view(COMPS, CONNS[:1] * 2, LINKS, {'Connectors Direction': 'uni'}, False)
        self.assertEqual(len(v['relations']), 1)


if __name__ == '__main__':
    unittest.main()
