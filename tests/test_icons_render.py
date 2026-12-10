"""Step G, icons renderer: the generated diagrams code draws what the view model says (no image needed)."""
import re

from viewsmith.rendering import icons

SPEC = {'Architectural Notation': 'boxes_and_arrows', 'Nested Components?': 'y', 'Explicit Connectors?': 'y',
        'Connectors Direction': 'uni'}


def el(n, name, parent=0, group=False, kind='service'):
    return {'n': n, 'name': name, 'kind': kind, 'parent': parent, **({'group': True} if group else {})}


def edges(code):
    """(from node, to node, label) of every edge line in the generated code."""
    return [(int(a), int(b), lab) for a, lab, b in
            re.findall(r"^    n(\d+) [>-]+ Edge\((?:label='([^']*)')?[^\n]*\) [>-]+ n(\d+)$", code, re.M)]


def test_member_to_own_container_is_not_drawn_to_another_member():
    view = {'dynamic': False, 'steps': [], 'elements': [el(1, 'Platform', group=True), el(2, 'Api', 1), el(3, 'Store', 1),
                                                          el(4, 'User', kind='actor')],
            'relations': [{'from': 2, 'to': 1, 'kind': 'uses', 'label': 'deploys into'},
                          {'from': 4, 'to': 2, 'kind': 'uses', 'label': 'calls'}]}
    code, _, notes, _ = icons.render(view, SPEC, 'x')
    assert [(a, b) for a, b, _ in edges(code)] == [(4, 2)]  # not Api -> Store
    assert any('one is inside the other' in n for n in notes)


def test_lint_reads_merged_edge_positions():
    from viewsmith.rendering import layout_linter as layout_lint
    one = 'e,100,10 0,0 30,0 60,0 90,0'
    merged = one + ';' + 'e,200,10 90,0 120,0 150,0 180,0'
    pl = layout_lint.spline(merged)  # a concentrate=true edge: two Bezier chains
    assert pl[0] == (0.0, 0.0) and pl[-1] == (180.0, 0.0) and len(pl) == 2 * len(layout_lint.spline(one))


def test_steps_numbered_without_gaps():
    view = {'dynamic': True, 'relations': [],
            'elements': [el(1, 'Front', group=True), el(2, 'Browser', 1), el(3, 'Api'), el(4, 'Db', kind='database')],
            'steps': [{'from': 2, 'to': 1, 'label': 'opens'}, {'from': 1, 'to': 3, 'label': 'calls'},
                      {'from': 3, 'to': 4, 'label': 'reads'}]}
    code, _, notes, _ = icons.render(view, SPEC, 'x')
    assert [lab.split('.')[0] for _, _, lab in edges(code)] == ['1', '2']


def test_backslashes_escaped_for_graphviz():
    view = {'dynamic': False, 'steps': [], 'elements': [el(1, 'C:\\temp\\'), el(2, 'Share\\', group=True), el(3, 'Api', 2),
                                                          el(4, 'Store', 2)],
            'relations': [{'from': 1, 'to': 2, 'kind': 'uses', 'label': 'path\\'}]}
    code, _, _, _ = icons.render(view, SPEC, 'x')
    node = re.search(r"n1 = \w+\('([^']*)'", code).group(1)
    cluster = re.search(r"Cluster\('([^']*)'\)", code).group(1)
    edge = re.search(r"Edge\(label='([^']*)', lhead='cluster_([^']*)'\)", code)
    assert node == 'C:\\\\\\\\temp\\\\\\\\'              # Python source of the DOT text C:\\temp\\ (each \ doubled)
    assert edge.group(1) == 'path\\\\\\\\' and edge.group(2) == cluster == 'Share\\\\\\\\'


def test_relation_to_group_and_to_its_first_member_both_drawn():
    view = {'dynamic': False, 'steps': [], 'elements': [el(1, 'Client', kind='client'), el(2, 'Backend', group=True),
                                                          el(3, 'Api', 2), el(4, 'Worker', 2)],
            'relations': [{'from': 1, 'to': 2, 'kind': 'uses', 'label': 'calls'},
                          {'from': 1, 'to': 3, 'kind': 'uses', 'label': 'calls'}]}
    code, _, _, _ = icons.render(view, SPEC, 'x')
    assert len(edges(code)) == 2


def test_group_named_legend_keeps_its_own_cluster():
    view = {'dynamic': False, 'steps': [], 'elements': [el(1, 'Legend', group=True), el(2, 'Api', 1), el(3, 'Store', 1)],
            'relations': [{'from': 2, 'to': 3, 'kind': 'uses', 'label': 'reads'}]}
    code, _, _, _ = icons.render(view, dict(SPEC, **{'Legend?': 'y'}), 'x')
    names = re.findall(r'Cluster\((["\'])(.*?)\1', code)
    assert len({n for _, n in names}) == len(names) == 2  # the group and the legend: two clusters, two names


def test_lint_ignores_only_the_legend_cluster():
    from viewsmith.rendering import layout_linter as layout_lint
    node = {'pos': '50,50', 'width': '1', 'height': '1'}
    g = {'objects': [{'_gvid': 0, 'name': 'cluster_API Legend', 'bb': '0,0,200,200', 'nodes': [1, 2]},
                     dict(node, _gvid=1), dict(node, _gvid=2)], 'edges': []}
    assert layout_lint.measure(g)['node_overlaps'] == 1  # a group named '... Legend' is part of the drawing


def test_box_in_box_keeps_steps():
    view = {'dynamic': True, 'relations': [],
            'elements': [el(1, 'User', kind='actor'), el(2, 'Payment', group=True), el(3, 'Payment Service', 2),
                         el(4, 'Db', kind='database')],
            'steps': [{'from': 1, 'to': 2, 'label': 'pay'}, {'from': 3, 'to': 4, 'label': 'store'}]}
    code, _, notes, _ = icons.render(view, SPEC, 'x')
    assert any('box-in-box' in n for n in notes)
    assert [(a, b, lab) for a, b, lab in edges(code)] == [(1, 3, '1. pay'), (3, 4, '2. store')]


def test_inherits_stays_one_way_when_connectors_are_bi():
    view = {'dynamic': False, 'steps': [], 'elements': [el(1, 'UserRepo'), el(2, 'BaseRepo')],
            'relations': [{'from': 1, 'to': 2, 'kind': 'inherits'}]}
    code, _, _, _ = icons.render(view, dict(SPEC, **{'Connectors Direction': 'bi', 'Nested Components?': 'n'}), 'x')
    line = next(l for l in code.splitlines() if 'arrowhead="empty"' in l)
    assert 'reverse=True' not in line and '>>' in line


def test_steps_only_view_has_no_plain_relation_legend_row():
    view = {'dynamic': True, 'elements': [el(1, 'User', kind='actor'), el(2, 'Web App'), el(3, 'Store', kind='database')],
            'relations': [], 'steps': [{'from': 1, 'to': 2, 'label': 'opens'}, {'from': 2, 'to': 3, 'label': 'saves'}]}
    code, _, _, _ = icons.render(view, dict(SPEC, **{'Legend?': 'y'}), 'x')
    assert 'scenario step' in code and '⟶</td><td' not in code.split('scenario step')[0][-200:] \
        and code.count('>relation<') == 0
