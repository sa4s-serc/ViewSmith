"""Step G, PlantUML renderer: the class diagram draws what the guard log says it draws."""
from viewsmith.rendering import plantuml

SPEC = {'Architectural Notation': 'UML', 'Shapes': 'rectangles', 'Colored?': 'y', 'Connectors Direction': 'uni',
        'Legend?': 'n', 'Nested Components?': 'y', 'Explicit Ports/Interfaces?': 'n', 'Explicit Connectors?': 'y',
        'Granularity': 'medium'}


def el(n, name, kind, parent=0, group=False):
    return {'n': n, 'name': name, 'kind': kind, 'parent': parent, **({'group': True} if group else {})}


VIEW = {'dynamic': False, 'steps': [],
        'elements': [el(1, 'Order', 'class'), el(2, 'Line', 'class', 1), el(3, 'Repo', 'class'),
                     el(4, 'Pkg', 'package', group=True), el(5, 'Inner', 'subsystem', 4, group=True),
                     el(6, 'Svc', 'service', 5), el(7, 'F', 'function', 4)],
        'relations': [{'from': 1, 'to': 2, 'kind': 'contains', 'label': 'contains'},
                      {'from': 3, 'to': 1, 'kind': 'uses', 'label': 'saves'},
                      {'from': 7, 'to': 3, 'kind': 'uses', 'label': 'uses'}]}


def test_empty_nested_group_is_not_drawn():
    guard = []
    text = '\n'.join(plantuml.render_class(VIEW, SPEC, guard))
    assert any(g.get('name') == 'Inner' and 'empty group' in g['reason'] for g in guard)
    assert '"Inner"' not in text


def test_composition_drawn_when_the_child_is_not_nested():
    text = '\n'.join(plantuml.render_class(VIEW, SPEC, []))  # Line's parent Order is a class: Line is drawn on top
    assert '*--' in text
