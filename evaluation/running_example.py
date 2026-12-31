"""Fig. 4: re-render the three views of the running example e-commerce-project with larger fonts.

The drawing code is read unchanged from data/views/<system>/sup2is_e-commerce-project; only the font sizes are scaled
by SCALE, so that the labels stay readable when the views are stacked in one column. Elements, relations, labels and
groups are not changed. The views are those of ViewSmith (K2 Horizon 7B), ArchView (Claude 3.5 Sonnet) and Claude Code
(Claude 3.5 Sonnet, data/views/claude_code).

Needs the `diagrams` and `graphviz` Python packages, and `plantuml` and `rsvg-convert` on PATH:
    python -m evaluation.running_example [OUT_DIR]       # default results/figures/
Writes ecommerce_viewsmith.pdf, ecommerce_archview.pdf and ecommerce_claudecode.pdf.
"""
import os
import re
import subprocess
import sys
import tempfile

SCALE = 2.5
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VIEWS = os.path.join(ROOT, 'data', 'views')
HERE = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.join(ROOT, 'results', 'figures')
KEY = 'sup2is_e-commerce-project'


def fs(size):
    return str(round(size * SCALE))


def scale_fontsizes(src):
    """fontsize='13' / "fontsize": "11" -> scaled values."""
    return re.sub(r"""(fontsize['"]?\s*[:=]\s*['"])(\d+)(['"])""",
                  lambda m: m.group(1) + fs(int(m.group(2))) + m.group(3), src)


def viewsmith():
    """ViewSmith on K2 Horizon 7B (Python `diagrams`)."""
    src = open(os.path.join(VIEWS, 'slm_k2', KEY, 'view.py')).read()
    src = scale_fontsizes(src)
    # Each Edge of `diagrams` sets its own label font (size 13), which overrides edge_attr; nodes with icons use 13.
    src = src.replace('Edge(label=', f"Edge(fontsize='{fs(13)}', label=")
    src = src.replace("filename='view', outformat='png'",
                      f"filename={os.path.join(HERE, 'ecommerce_viewsmith')!r}, outformat='pdf', "
                      f"node_attr={{'fontsize': '{fs(13)}'}}")
    exec(compile(src, 'viewsmith_view.py', 'exec'), {})


def archview():
    """ArchView on Claude 3.5 Sonnet (Python `graphviz`; default edge font size 14)."""
    src = open(os.path.join(VIEWS, 'archview_claude35', KEY, 'view.py')).read()
    src = scale_fontsizes(src)
    src = src.replace("dot.attr(rankdir='TB', splines='ortho')",
                      f"dot.attr(rankdir='TB', splines='ortho', fontsize='{fs(14)}')\n"
                      f"dot.attr('edge', fontsize='{fs(14)}')")
    src = re.sub(r"dot\.render\([^)]*\)",
                 f"dot.render({os.path.join(HERE, 'ecommerce_archview')!r}, format='pdf', cleanup=True)", src)
    exec(compile(src, 'archview_view.py', 'exec'), {})


def claude_code():
    """Claude Code with Claude 3.5 Sonnet (PlantUML; default font size 14)."""
    src = open(os.path.join(VIEWS, 'claude_code', KEY, 'view.puml')).read()
    src = src.replace('@startuml', f'@startuml\nskinparam defaultFontSize {fs(14)}', 1)
    with tempfile.TemporaryDirectory() as tmp:
        p = os.path.join(tmp, 'cc.puml')
        open(p, 'w').write(src)
        subprocess.run(['plantuml', '-tsvg', p], check=True)
        svg = [f for f in os.listdir(tmp) if f.endswith('.svg')][0]
        subprocess.run(['rsvg-convert', '-f', 'pdf', '-o', os.path.join(HERE, 'ecommerce_claudecode.pdf'),
                        os.path.join(tmp, svg)], check=True)


if __name__ == '__main__':
    os.makedirs(HERE, exist_ok=True)
    viewsmith()
    archview()
    claude_code()
