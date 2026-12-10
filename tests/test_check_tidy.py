"""Step F repairs: a V5 flip forgets the code direction; 'connected' is measured after the size repair; a
containment cycle is broken at its own last member."""
from collections import Counter

from viewsmith.rendering.view_checker import check
from viewsmith.design.connector import build_view
from viewsmith.rendering.view_tidy import tidy


def comps(names, kind='service'):
    return [{'name': n, 'type': kind, 'responsibility': 'x', 'files': 1, 'ground': 'files'} for n in names]


def test_v5_flip_drops_code_direction():
    spec = {'Architectural Styles': 'layered', 'Connectors Direction': 'uni', 'Nested Components?': 'n'}
    cs = comps(['Presentation Layer', 'Data Repository'], 'layer')
    conns = [{'from': 'Presentation Layer', 'to': 'Data Repository', 'label': 'used by presentation', 'basis': 'code'}]
    view, _ = tidy(build_view(cs, conns, {(0, 1, 'imports'): 3}, spec, False), spec)
    (r,) = view['relations']
    assert (r['from'], r['to']) == (1, 2)  # the code's direction: Presentation imports Repository


def test_connected_is_measured_after_size_repair():
    names = [f'S{i}' for i in range(11)] + ['X', 'Y']
    conns = [{'from': f'S{i}', 'to': f'S{(i + 1) % 11}', 'label': 'calls', 'basis': 'code'} for i in range(11)]
    conns.append({'from': 'X', 'to': 'Y', 'label': 'calls', 'basis': 'code'})
    spec = {'Granularity': 'high', 'Nested Components?': 'n', 'Connectors Direction': 'uni', 'Explicit Connectors?': 'y'}
    cs = comps(names)
    view, report = check(build_view(cs, conns, {}, spec, False), cs, spec, {'service'})
    deg = Counter(n for r in view['relations'] for n in (r['from'], r['to']))
    stranded = [e for e in view['elements'] if not deg[e['n']]]
    assert stranded and report['checks']['connected'] is False


def test_cycle_broken_at_its_own_member():
    cs = comps(['X', 'A', 'B', 'C', 'D'])
    conns = [{'from': a, 'to': b, 'label': 'calls', 'basis': 'code'} for a, b in (('X', 'A'), ('A', 'B'), ('C', 'D'), ('D', 'X'))]
    groups = [{'name': 'A', 'members': ['X', 'B']}, {'name': 'B', 'members': ['A']}]
    spec = {'Nested Components?': 'y', 'Granularity': 'high', 'Connectors Direction': 'uni'}
    view, report = check(build_view(cs, conns, {}, spec, False, groups), cs, spec, {'service'})
    parent = {e['name']: e['parent'] for e in view['elements']}
    a = next(e['n'] for e in view['elements'] if e['name'] == 'A')
    assert parent['X'] == a  # X was only nested in the cycle, not part of it
    assert sum('containment cycle' in f for f in report['fixes']) == 1
