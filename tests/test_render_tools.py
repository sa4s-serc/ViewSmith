"""Step G's tools are checked before a run starts, so a missing library stops the run instead of leaving every view
unrendered."""
import pytest

from viewsmith.rendering import check_tools


def test_missing_diagrams_python_stops_the_run(monkeypatch):
    monkeypatch.setenv('ARCHVIEW_DIAGRAMS_PYTHON', '/usr/bin/false')  # exits 1: as if `import diagrams` failed
    with pytest.raises(SystemExit, match='diagrams library'):
        check_tools()
