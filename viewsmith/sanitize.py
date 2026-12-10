"""Contamination hygiene: the reference view must never reach the approach. Code only, no model.

One set of rules, used in two places so they cannot drift apart:
- on disk, by dataset/clean_pipeline.py, when a repository is exported into data/repos_clean/;
- at read time, by the approach (repo.doc_texts, indexing/fact_extractor.py), as a second line of defence.

Every rule keeps the number of lines, so a fact's file:line citation still points at the same line.

What is removed from documentation (README, .md, .rst, .adoc, .html):
- diagram code blocks: fenced Mermaid / PlantUML / DOT / D2 / ... (``` or ~~~, also MyST ```{mermaid}),
  @startuml ... @enduml, RST diagram directives (.. mermaid::, .. uml::, .. graphviz:: ...);
- pictures: Markdown images, HTML <img>, <picture>, <object>, <embed>, inline <svg>, <div class="mermaid">,
  RST .. image:: / .. figure:: blocks (with their alt text and caption), AsciiDoc image::;
- links to image or diagram files (the link text stays) and to diagram tools (draw.io, Lucidchart, Miro ...);
- bare file names or URLs of images and diagrams;
- data:image URIs (embedded pictures).

Jupyter notebooks: image attachments of cells and image outputs are removed (a notebook can carry the reference
picture itself, base64-encoded: a test repository did); when the approach reads a notebook, the documentation
rules apply to the text of every cell, code cells included (a savefig('.../x.png') path is emptied too).
Every other text file: data:image URIs are removed.
"""
import json
import re

IMG_EXT = (r'(png|jpe?g|gif|svgz?|bmp|webp|tiff?|ico|drawio|dio|vsdx?|puml|plantuml|dot|gv|mmd|mermaid|excalidraw|'
           r'uxf|pdf)')
DIAGRAM_LANGS = (r'(mermaid|plantuml|puml|uml|dot|graphviz|d2|nomnoml|pikchr|kroki|ditaa|svgbob|blockdiag|seqdiag|'
                 r'actdiag|nwdiag|structurizr|c4plantuml|bpmn|wavedrom|excalidraw)')
DIAGRAM_HOSTS = (r'(app\.diagrams\.net|viewer\.diagrams\.net|(www\.)?draw\.io|(www\.)?lucidchart\.com|lucid\.app|'
                 r'miro\.com|excalidraw\.com|(www\.)?plantuml\.com/plantuml|mermaid\.ink|kroki\.io|'
                 r'github\.com/user-attachments|user-images\.githubusercontent\.com|'
                 r'private-user-images\.githubusercontent\.com)')
DATA_URI = re.compile(r'data:image/[a-z0-9.+-]+(;[a-z0-9=.+-]+)*,[^\s"\'()<>]*', re.I)

# Blocks that may span several lines. Each match is replaced by as many newlines as it held (line numbers kept).
# \r? before the line end: Windows line endings (a fence closed by "```\r" was missed before).
_BLOCKS = [
    # closed by a fence of the same character at least as long, or open to the end (CommonMark); {.mermaid} (pandoc)
    re.compile(r'^[ \t]*((`){3,}|(~){3,})[ \t]*\{?\.?' + DIAGRAM_LANGS + r'\b[^\n]*\n.*?(^[ \t]*\1(\2|\3)*[ \t]*\r?$|\Z)',
               re.I | re.M | re.S),
    re.compile(r'^[ \t]*@start(\w+)\b.*?^[ \t]*@end\1\b[^\n]*', re.I | re.M | re.S),       # any @startX ... @endX
    re.compile(r'^[ \t]*#\+begin_src[ \t]+' + DIAGRAM_LANGS + r'\b.*?^[ \t]*#\+end_src\b[^\n]*', re.I | re.M | re.S),  # Org
    re.compile(r'^([ \t]*)\.\.[ \t]+(mermaid|uml|plantuml|graphviz|digraph|graph|kroki|blockdiag|seqdiag|image|figure)'
               r'::[^\n]*(\n(\1[ \t]+[^\n]*|[ \t]*\r?)(?=\n|\Z))*', re.I | re.M),  # \Z: a body at the file's end
    re.compile(r'<svg\b.*?</svg\s*>', re.I | re.S),
    re.compile(r'<(div|pre)\b[^>]*\bclass\s*=\s*["\'][^"\']*\bmermaid\b[^"\']*["\'][^>]*>.*?</\1\s*>', re.I | re.S),
    re.compile(r'<img\b(?:"[^"]*"|\'[^\']*\'|[^>"\'])*>', re.I),  # a '>' inside a quoted attribute
    re.compile(r'<(picture|object|embed)\b.*?(</\1\s*>|/>|>)', re.I | re.S),
]
# Rules applied line by line, in this order. (pattern, replacement)
_LINES = [
    (DATA_URI, ''),
    (re.compile(r'!\[[^\]]*\]\([^)]*\)'), ''),                                                 # ![alt](src)
    (re.compile(r'!\[[^\]]*\]\[[^\]]*\]'), ''),                                                # ![alt][ref]
    (re.compile(r'^\s*\[[^\]]+\]:\s*\S+\.' + IMG_EXT + r'\S*.*$', re.I), ''),                  # [ref]: x.png
    (re.compile(r'^\s*image::?[^\s\[]*\[[^\]]*\]', re.I), ''),                                 # AsciiDoc image::
    (re.compile(r'\[([^\]]*)\]\([^)]*\.' + IMG_EXT + r'(\?[^)]*)?\)', re.I), r'\1'),           # [text](x.png)
    (re.compile(r'\[([^\]]*)\]\(https?://' + DIAGRAM_HOSTS + r'[^)]*\)', re.I), r'\1'),        # [text](draw.io/...)
    (re.compile(r'https?://' + DIAGRAM_HOSTS + r'\S*', re.I), ''),
    (re.compile(r'\S+\.' + IMG_EXT + r'\b(\?\S*)?', re.I), ''),                                # bare x.png
]


def _blank(m):
    return '\n' * m.group(0).count('\n')


def strip_doc(text):
    """Documentation text without diagrams, pictures and references to them; same number of lines.
    Returns (text, number of lines changed)."""
    s = text
    for p in _BLOCKS:
        s = p.sub(_blank, s)
    out = []
    for raw in s.splitlines(keepends=True):
        eol = '\r\n' if raw.endswith('\r\n') else ('\n' if raw.endswith('\n') else '')
        body = raw[:-len(eol)] if eol else raw
        for p, r in _LINES:
            body = p.sub(r, body)
        out.append(body + eol)
    new = ''.join(out)
    old_lines, new_lines = text.splitlines(), new.splitlines()
    changed = sum(1 for a, b in zip(old_lines, new_lines) if a != b) + abs(len(old_lines) - len(new_lines))
    return new, changed


DOC_FILE = re.compile(r'(^readme|\.(md|mdx|markdown|rst|adoc|asciidoc|org|textile|wiki|html?|txt)$)', re.I)
_PICTURE_MIME = re.compile(r'^(image/|application/pdf$|png$|jpeg$|svg$|pdf$)', re.I)  # nbformat 4, and 3 (png, svg)
_HTML_PICTURE = re.compile(r'<img\b|<svg\b|data:image/', re.I)
# read time: the value of an image MIME key in a notebook's JSON (a string, or a list of strings)
_NB_PICTURE_VALUE = re.compile(r'("(image/[\w.+-]+|application/pdf)"\s*:\s*)'
                               r'("(?:[^"\\]|\\.)*"|\[\s*(?:"(?:[^"\\]|\\.)*"\s*,?\s*)*\])', re.I)


# an SVG given inline after the comma (data:image/svg+xml;utf8,<svg>...</svg>): DATA_URI stops at the first '<'
DATA_SVG = re.compile(r'data:image/svg\+xml[^,<>"\']*,\s*<svg\b.*?</svg\s*>', re.I | re.S)


def strip_embedded(text):
    """Any text file: data:image URIs removed (one line each, so line numbers are kept)."""
    new = DATA_URI.sub('', DATA_SVG.sub(_blank, text))
    return new, sum(1 for a, b in zip(text.splitlines(), new.splitlines()) if a != b)


def _source(cell):
    src = cell.get('source', cell.get('input', ''))
    return ''.join(src) if isinstance(src, list) else str(src)


def strip_notebook(text):
    """On disk: the notebook rewritten without picture attachments and picture outputs, its Markdown cells cleaned.
    Returns (text, number of things removed). Not valid JSON: data URIs removed as plain text."""
    try:
        nb = json.loads(text)
    except ValueError:
        return strip_embedded(text)
    changes = 0
    cells = list(nb.get('cells', [])) + [c for ws in nb.get('worksheets', []) for c in ws.get('cells', [])]
    for cell in cells:
        if cell.pop('attachments', None) is not None:
            changes += 1
        if cell.get('cell_type') in ('markdown', 'raw', 'heading'):
            src = _source(cell)
            new, n = strip_doc(src)
            if n:
                cell['source'] = new.splitlines(keepends=True) if isinstance(cell.get('source'), list) else new
                changes += n
        for out in cell.get('outputs') or []:
            for holder in (out.get('data'), out):  # nbformat 4 keeps MIME data under 'data', nbformat 3 on the output
                if not isinstance(holder, dict):
                    continue
                for mime in list(holder):
                    val = holder[mime]
                    html = ''.join(val) if isinstance(val, list) else str(val)
                    if _PICTURE_MIME.match(mime) or (mime in ('text/html', 'html') and _HTML_PICTURE.search(html)):
                        del holder[mime]
                        changes += 1
    if not changes:
        return text, 0
    return json.dumps(nb, indent=1, ensure_ascii=False) + '\n', changes


_NB_STRING_LINE = re.compile(r'^(\s*(?:"source"\s*:\s*)?)("(?:[^"\\]|\\.)*")(\s*,?\s*)$')  # list item, or "source": "..."


def _strip_cell_strings(text):
    """The documentation rules on what the notebook's string lines say, not on their JSON form (a mermaid fence in
    a Markdown cell is written "```mermaid\\n",). Each run of string lines (one cell's source, as nbformat writes it)
    is decoded, cleaned as one text, and a changed line is emptied to "" in place; same line count."""
    lines = text.split('\n')
    i = 0
    while i < len(lines):
        if not _NB_STRING_LINE.match(lines[i]):
            i += 1
            continue
        j = i
        while j < len(lines) and _NB_STRING_LINE.match(lines[j]):
            j += 1
        try:
            decoded = [json.loads(_NB_STRING_LINE.match(l).group(2)) for l in lines[i:j]]
        except ValueError:
            i = j
            continue
        for k, d in enumerate(decoded):  # a cell's whole source as one string ("```mermaid\\ngraph TD\\n..."):
            if '\n' in d.rstrip('\r\n'):  # cleaned as its own text, kept on its one line
                new = strip_doc(d)[0]
                if new != d:
                    m = _NB_STRING_LINE.match(lines[i + k])
                    lines[i + k] = m.group(1) + json.dumps(new) + m.group(3)
                    decoded[k] = ''
        flat = [d.replace('\r', ' ').replace('\n', ' ') for d in decoded]  # one decoded string per line
        cleaned = strip_doc('\n'.join(flat))[0].split('\n')
        for k, (a, b) in enumerate(zip(flat, cleaned)):
            if a != b:
                m = _NB_STRING_LINE.match(lines[i + k])
                lines[i + k] = m.group(1) + json.dumps(b) + m.group(3)
        i = j
    return '\n'.join(lines)


def strip_notebook_lines(text):
    """Read time: picture values in the notebook's JSON emptied, then the documentation rules on the JSON lines and
    on what the cells' strings say; same line count."""
    new = _NB_PICTURE_VALUE.sub(lambda m: m.group(1) + '""' + '\n' * m.group(3).count('\n'), text)
    new, _ = strip_doc(new)
    new = _strip_cell_strings(new)
    return new, sum(1 for a, b in zip(text.splitlines(), new.splitlines()) if a != b)


def sanitize_text(rel, text, on_disk=False):
    """The rules for one file, chosen by its name. Returns (text, number of changes)."""
    name = rel.replace('\\', '/').rsplit('/', 1)[-1]
    if name.lower().endswith('.ipynb'):
        return strip_notebook(text) if on_disk else strip_notebook_lines(text)
    if DOC_FILE.search(name):
        return strip_doc(text)
    if 'data:image/' in text.lower():
        return strip_embedded(text)
    return text, 0


# Diagram source files: never read and never kept, since one of them may be the reference view itself.
DIAGRAM_SOURCE_EXT = {'.uxf', '.puml', '.plantuml', '.pu', '.iuml', '.drawio', '.dio', '.mdj', '.xmi', '.uml',
                      '.archimate', '.dia', '.graphml', '.mmd', '.mermaid', '.excalidraw', '.vsdx', '.vsd', '.gliffy',
                      '.c4', '.dsl', '.dot', '.gv', '.d2', '.wsd', '.bpmn', '.xdot', '.svgz'}
# ... and recognised by content, in files whose extension does not tell (a draw.io diagram saved as .xml reached the
# extractor once). Whole file read, up to MAX_SNIFF bytes.
DIAGRAM_SNIFF_EXT = {'.xml', '.html', '.htm', '.txt', '.json', '.svg', ''}
MAX_SNIFF = 1_000_000
DIAGRAM_CONTENT = re.compile(
    rb'<mxfile|<mxGraphModel|&lt;mxfile|&lt;mxGraphModel|<diagram\b|<bpmn|'      # draw.io (also HTML-escaped), BPMN
    rb'^\s*@startuml|'                                                            # PlantUML
    rb'^\s*(strict\s+)?digraph\b|^\s*(strict\s+)?graph\s+("[^"]*"|\w+)?\s*\{|'    # Graphviz DOT
    rb'^\s*(graph|flowchart)\s+(TD|LR|TB|BT|RL)\b|'                               # Mermaid
    rb'^\s*(sequenceDiagram|classDiagram|stateDiagram(-v2)?|erDiagram|C4Context|C4Container|C4Component|'
    rb'C4Deployment|architecture-beta|block-beta)\s*$|'
    rb'"type"\s*:\s*"excalidraw"|"softwareSystems"\s*:',                          # Excalidraw, Structurizr JSON
    re.I | re.M)
# Python that draws a diagram with mingrammer `diagrams` (the library ArchView itself renders with): such a script is
# often the source of the reference picture.
DIAGRAM_CODE = re.compile(rb'^[ \t]*(from[ \t]+diagrams(\.[\w.]+)?[ \t]+import\b|import[ \t]+diagrams\b)', re.M)


def diagram_file(name, path):
    """Why the file is a diagram source ('by extension', 'by content', 'diagram code'), or None."""
    low = name.lower()
    ext = '.' + low.rsplit('.', 1)[1] if '.' in low else ''
    if ext in DIAGRAM_SOURCE_EXT:
        return 'diagram source by extension'
    if ext in DIAGRAM_SNIFF_EXT or ext == '.py':
        try:
            with open(path, 'rb') as fh:
                head = fh.read(MAX_SNIFF)
        except OSError:
            return None
        if ext == '.py':
            return 'diagram code (mingrammer diagrams)' if DIAGRAM_CODE.search(head) else None
        if DIAGRAM_CONTENT.search(head):
            return 'diagram source by content'
    return None
