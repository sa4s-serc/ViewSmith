"""graph_metrics.from_view keeps a scenario step drawn against an existing relation's direction (it is drawn)."""
from evaluation.graph_metrics.graphs import from_view


def test_reverse_step_kept():
    view = {'elements': [{'n': 1, 'name': 'A'}, {'n': 2, 'name': 'B'}],
            'relations': [{'from': 1, 'to': 2, 'label': 'calls'}],
            'steps': [{'from': 2, 'to': 1, 'label': 'reply'}, {'from': 1, 'to': 2, 'label': 'again'}]}
    assert len(from_view(view).edges) == 2  # A -> B (relation; the same-direction step adds nothing) and B -> A


def test_double_colon_in_a_name_is_not_a_level():
    from evaluation.graph_metrics.graphs import build
    g = build([('g', 'Core', None, True), ('a', 'net::Socket', 'g', False)], [])
    assert g.entity_nodes == ['Core::net.Socket']
