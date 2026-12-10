"""Tests of the contamination rules (viewsmith/sanitize.py). Run: python -m unittest discover tests"""
import json
import os
import tempfile
import unittest

from viewsmith.sanitize import diagram_file, sanitize_text, strip_doc


def clean(t):
    out, _ = strip_doc(t)
    assert out.count('\n') == t.count('\n'), 'line count changed'
    return out


class DiagramBlocks(unittest.TestCase):
    def test_mermaid_fence_lf_and_crlf(self):
        for eol in ('\n', '\r\n'):
            t = eol.join(['intro', '```mermaid', 'graph LR', 'A-->B', '```', 'after', ''])
            out = clean(t)
            self.assertNotIn('A-->B', out)
            self.assertIn('intro', out); self.assertIn('after', out)

    def test_myst_and_tilde_fences(self):
        out = clean('x\n```{mermaid}\nflowchart LR\nA-->B\n```\n~~~plantuml\nA -> B\n~~~\ny\n')
        self.assertNotIn('A-->B', out); self.assertNotIn('A -> B', out); self.assertIn('y', out)

    def test_ordinary_code_fence_kept(self):
        t = '```python\nimport os\n```\n'
        self.assertEqual(clean(t), t)

    def test_startuml(self):
        out = clean('a\n@startuml\nA -> B\n@enduml\nb\n')
        self.assertNotIn('A -> B', out); self.assertIn('b', out)

    def test_rst_directives(self):
        t = ('Intro.\n\n.. mermaid::\n\n   graph LR\n   A-->B\n\nNext paragraph.\n\n'
             '.. figure:: arch.png\n   :alt: API Gateway to Lambda\n\n   Caption: the system architecture\n\nEnd.\n')
        out = clean(t)
        for gone in ('A-->B', 'API Gateway to Lambda', 'Caption', 'arch.png'):
            self.assertNotIn(gone, out)
        for kept in ('Intro.', 'Next paragraph.', 'End.'):
            self.assertIn(kept, out)

    def test_inline_svg_and_mermaid_div(self):
        out = clean('<p>x</p>\n<svg width="1">\n<text>Order service</text>\n</svg>\n'
                    '<div class="mermaid">\ngraph LR\nA-->B\n</div>\n<p>y</p>\n')
        self.assertNotIn('Order service', out); self.assertNotIn('A-->B', out); self.assertIn('<p>y</p>', out)


class Pictures(unittest.TestCase):
    def test_markdown_images_and_links(self):
        out = clean('![Architecture](docs/arch.png)\nSee [the diagram](docs/arch.drawio) here.\n[ref]: img/a.png\n')
        self.assertNotIn('arch.png', out); self.assertNotIn('Architecture', out)
        self.assertIn('See the diagram here.', out)

    def test_multiline_img_alt_text(self):
        out = clean('<img src="a.png"\n     alt="API Gateway calls Lambda">\ntext\n')
        self.assertNotIn('Lambda', out); self.assertIn('text', out)

    def test_diagram_tool_links(self):
        out = clean('[UML Diagram](https://app.diagrams.net/#G1abc) and https://lucid.app/x/y done\n')
        self.assertIn('UML Diagram', out); self.assertNotIn('diagrams.net', out); self.assertNotIn('lucid.app', out)

    def test_data_uri(self):
        out = clean('<a href="data:image/png;base64,iVBORw0KGgo=">x</a>\n')
        self.assertNotIn('iVBOR', out)

    def test_asciidoc_image(self):
        out = clean('image::docs/arch.png[Order service and Postgres]\ntext\n')
        self.assertNotIn('Order service', out)

    def test_prose_untouched(self):
        t = 'The API gateway forwards requests to the order service, which writes to PostgreSQL.\n'
        self.assertEqual(clean(t), t)


PNG = 'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNkYPhfDwAChwGA60e6kgAAAABJRU5ErkJggg=='
NOTEBOOK = json.dumps({'nbformat': 4, 'nbformat_minor': 2, 'metadata': {}, 'cells': [
    {'cell_type': 'markdown', 'metadata': {}, 'source': ['# Demo\n', '![arch](attachment:dag_scheduler_architecture.png)\n'],
     'attachments': {'dag_scheduler_architecture.png': {'image/png': PNG}}},
    {'cell_type': 'code', 'metadata': {}, 'execution_count': 1, 'source': ['plot(x)\n'], 'outputs': [
        {'output_type': 'display_data', 'metadata': {}, 'data': {'image/png': PNG, 'text/plain': ['<Figure>']}},
        {'output_type': 'execute_result', 'metadata': {}, 'execution_count': 1,
         'data': {'text/html': ['<img src="data:image/png;base64,' + PNG + '">'], 'text/plain': ['ok']}}]}]}, indent=1)


class Notebooks(unittest.TestCase):
    def test_on_disk_removes_pictures_keeps_code(self):
        out, n = sanitize_text('demo/x.ipynb', NOTEBOOK, on_disk=True)
        self.assertGreater(n, 0)
        self.assertNotIn(PNG[:20], out); self.assertNotIn('attachment:', out)
        nb = json.loads(out)  # still a valid notebook
        self.assertEqual(nb['cells'][1]['source'], ['plot(x)\n'])
        self.assertEqual(nb['cells'][1]['outputs'][0]['data'], {'text/plain': ['<Figure>']})
        self.assertNotIn('attachments', nb['cells'][0])
        self.assertEqual(sanitize_text('demo/x.ipynb', out, on_disk=True)[1], 0)  # idempotent

    def test_read_time_keeps_lines(self):
        out, n = sanitize_text('demo/x.ipynb', NOTEBOOK)
        self.assertGreater(n, 0)
        self.assertNotIn(PNG[:20], out)
        self.assertEqual(out.count('\n'), NOTEBOOK.count('\n'))

    def test_css_data_uri(self):
        css = '.logo { background: url(data:image/png;base64,' + PNG + '); }\n.x { color: red; }\n'
        out, n = sanitize_text('web/site.css', css)
        self.assertEqual(n, 1); self.assertNotIn(PNG[:20], out); self.assertIn('color: red', out)

    def test_plain_code_untouched(self):
        src = 'import os\nprint("architecture.png is generated")\n'
        self.assertEqual(sanitize_text('a/b.py', src), (src, 0))


class DiagramFiles(unittest.TestCase):
    CASES = {  # file name, content, is it a diagram source?
        'arch.drawio': ('', True),
        'SecurityPostureArchitecture.xml': ('<mxfile host="app.diagrams.net"><diagram>', True),
        'export.html': ('<div class="geDiagramContainer" data-mxgraph="{&quot;xml&quot;:&quot;&lt;mxfile', True),
        'arch.txt': ('flowchart LR\n  A --> B\n', True),
        'seq': ('sequenceDiagram\n  A->>B: hi\n', True),
        'g.txt': ('strict digraph G {\n a -> b\n}\n', True),
        'workspace.json': ('{"model": {"softwareSystems": []}}', True),
        'sketch.json': ('{"type": "excalidraw", "elements": []}', True),
        'draw_arch.py': ('from diagrams import Diagram\nfrom diagrams.aws.compute import EC2\n', True),
        'app.py': ('import os\nfrom flask import Flask\n', False),
        'notes.txt': ('The graph of services is described in the wiki.\n', False),
        'package.json': ('{"name": "web", "dependencies": {"react": "18"}}', False),
        'pom.xml': ('<project><modelVersion>4.0.0</modelVersion></project>', False),
    }

    def test_cases(self):
        with tempfile.TemporaryDirectory() as d:
            for name, (content, expected) in self.CASES.items():
                p = os.path.join(d, name)
                open(p, 'w').write(content)
                self.assertEqual(bool(diagram_file(name, p)), expected, name)


if __name__ == '__main__':
    unittest.main()
