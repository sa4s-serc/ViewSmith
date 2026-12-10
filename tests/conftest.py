import os
import pytest

R2A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'external', 'r2abench', 'extracted', 'R2ABench')
NEEDS_R2A = {'test_component_diagram_uses_r2abench_parser', 'test_plantuml_library_intercepted'}


def pytest_collection_modifyitems(items):
    if os.path.isdir(R2A):
        return
    skip = pytest.mark.skip(reason="needs R2ABench's PlantUML parser in external/r2abench (see README)")
    for it in items:
        if it.name in NEEDS_R2A:
            it.add_marker(skip)
