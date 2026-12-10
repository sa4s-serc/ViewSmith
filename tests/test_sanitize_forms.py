"""Diagram and picture forms the first rules let through (2026-11-26 review); each must be removed, line count kept."""
import json

import pytest

from viewsmith.sanitize import sanitize_text

CASES = {
    'longer closing fence': ('README.md', 'x\n```mermaid\ngraph TD\nA-->SecretDB\n````\ny\n'),
    'unclosed fence': ('README.md', 'x\n```mermaid\ngraph TD\nA-->SecretDB\n'),
    'pandoc fence': ('README.md', '```{.mermaid}\ngraph TD\nA-->SecretDB\n```\n'),
    'mdx doc': ('docs/architecture.mdx', '```mermaid\ngraph TD\nA-->SecretDB\n```\n![arch](arch.png)\n'),
    'org block': ('ARCHITECTURE.org', '#+begin_src mermaid\ngraph TD\nA-->SecretDB\n#+end_src\n'),
    '@startdot': ('README.md', '@startdot\ndigraph G { A -> SecretDB }\n@enddot\n'),
    'img with > in alt': ('README.md', '<img alt="Web > SecretDB" src="a.png">\n'),
    'notebook cell lines': ('x.ipynb', json.dumps({'cells': [{'cell_type': 'markdown', 'source': [
        '```mermaid\n', 'graph TD\n', 'A-->SecretDB\n', '```\n']}]}, indent=1)),
    'notebook cell string': ('x.ipynb', json.dumps({'cells': [{'cell_type': 'markdown',
                                                              'source': '```mermaid\ngraph TD\nA-->SecretDB\n```'}]}, indent=1)),
    'inline svg data uri': ('a.js', 'const u = "data:image/svg+xml;utf8,<svg><text>SecretDB</text></svg>";\n'),
}


@pytest.mark.parametrize('name', CASES)
def test_form_removed(name):
    rel, text = CASES[name]
    out, _ = sanitize_text(rel, text)
    assert 'SecretDB' not in out and '.png' not in out
    assert out.count('\n') == text.count('\n')


def test_rst_figure_caption_at_end_of_file_is_removed():
    from viewsmith.sanitize import sanitize_text
    out, _ = sanitize_text('docs/a.rst', 'Intro\n\n.. figure:: arch.png\n\n   Caption: the order service talks to Kafka')
    assert 'Kafka' not in out and 'Intro' in out


def test_test_file_names():
    from viewsmith.indexing.file_selector import TEST_RE
    assert not any(TEST_RE.search(f) for f in ('latest.js', 'contest.py', 'src/greatest.go', 'protest.ts'))
    assert all(TEST_RE.search(f) for f in ('FooTest.java', 'FooTests.cs', 'test.py', 'tests/x.py', 'x_test.go'))
