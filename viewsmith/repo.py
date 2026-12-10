"""Reading a repository: documentation, vendored folders, code and config files, and the import graph. No model."""
import os
import re

from viewsmith.sanitize import strip_doc

SKIP_DIRS = {'node_modules', 'vendor', 'third_party', 'thirdparty', '.git', 'dist', 'build', 'site-packages', 'venv'}
# Third-party code is not the system. A folder below the root is vendored when git lists it as a submodule, or when it
# carries its own licence file and nothing ties that licence to the project: a named copyright holder that shares no
# word with the root licence's holder or the repository's owner (the folder name is <owner>_<repo>), or, when no holder
# is named, a licence text that differs from the root licence's. A monorepo package whose licence names the project's
# holder or repeats the root licence is the project's own. Common vendoring conventions, not tuned on any repository.
LICENSE_FILE = re.compile(r'^(licen[cs]e|copying)(\.[a-z]+)?$', re.I)
COPYRIGHT = re.compile(r'(?i)^\W*copyright\b(.*)$')
MARK = re.compile(r'(?i)\(c\)|©|&copy;|\b(19|20)\d\d\b')  # a holder line carries a year or a copyright sign
NOT_HOLDER = re.compile(r'(?i)[<\[{]|free software foundation|^\W*(notice|holders?|owners?|licen[cs]e|statement)\b')
HOLDER_STOP = {'inc', 'ltd', 'llc', 'gmbh', 'corp', 'corporation', 'co', 'company', 'the', 'and', 'its', 'affiliates',
               'contributors', 'authors', 'all', 'rights', 'reserved', 'by', 'of', 'see', 'license', 'mit', 'org', 'www',
               'com', 'http', 'https', 'github', 'project', 'team', 'for', 'software', 'foundation', 'developers', 'group',
               'limited', 'university', 'technologies', 'labs'}
WALK_SKIP = {'.git', 'node_modules', 'site-packages', 'venv'}
_VENDORED = {}


def licence_holder(folder, files):
    """Word set of the copyright holder named in a folder's licence file; empty when none is named."""
    for f in sorted(files):
        if LICENSE_FILE.match(f):
            try:
                text = open(os.path.join(folder, f), encoding='utf-8', errors='ignore').read(20000)
            except OSError:
                continue
            for line in re.sub(r'<[^>]+>', ' ', text).splitlines():
                m = COPYRIGHT.match(line)
                if not m or not MARK.search(m.group(1)):
                    continue
                name = MARK.sub(' ', m.group(1))
                if NOT_HOLDER.search(name):
                    continue
                words = {w for w in re.findall(r'[a-z0-9]{2,}', name.lower()) if not w.isdigit()} - HOLDER_STOP
                if words:
                    return words
    return set()


def licence_text(folder, files):
    for f in sorted(files):
        if LICENSE_FILE.match(f):
            try:
                return ' '.join(open(os.path.join(folder, f), encoding='utf-8', errors='ignore').read(20000).lower().split())
            except OSError:
                pass
    return ''


def vendored_dirs(repo):
    """Relative paths of vendored folders of a repository (cached)."""
    if repo in _VENDORED:
        return _VENDORED[repo]
    out = set()
    gm = os.path.join(repo, '.gitmodules')
    if os.path.exists(gm):
        out |= {m.strip().strip('/') for m in re.findall(r'^\s*path\s*=\s*(.+)$', open(gm, errors='ignore').read(), re.M)}
    owner = os.path.basename(os.path.normpath(repo)).split('_', 1)[0]
    project = set(re.findall(r'[a-z0-9]{2,}', owner.lower())) - HOLDER_STOP
    root_text = ''
    for root, dirs, files in os.walk(repo):
        dirs[:] = sorted(d for d in dirs if d.lower() not in WALK_SKIP and not d.startswith('.'))
        rel = os.path.relpath(root, repo)
        if rel == '.':
            project |= licence_holder(root, files)
            root_text = licence_text(root, files)
            continue
        if any(LICENSE_FILE.match(f) for f in files):
            holder = licence_holder(root, files)
            own = bool(holder & project) if holder else bool(root_text) and licence_text(root, files) == root_text
            if not own:
                out.add(rel.replace(os.sep, '/')); dirs[:] = []
    _VENDORED[repo] = out
    return out


def is_vendored(path, vend):
    path = path.split(':')[0].strip('/')
    return any(path == v or path.startswith(v + '/') for v in vend)


# Documentation text with image references removed (contamination hygiene): in 32 of 39 development repositories
# the README links the image that became the reference view. The prose stays; the reference itself is removed.
# The rules live in sanitize.py, shared with the dataset cleaner (dataset/clean_pipeline.py).
def strip_images(text):
    return re.sub(r'\n{3,}', '\n\n', strip_doc(text)[0])


def strip_images_preserve_lines(text):
    """Sanitize image references and inline diagram blocks while keeping identical line count and numbering."""
    return strip_doc(text)[0]


DOC_FILE = re.compile(r'(^readme|\.(md|markdown|rst|adoc)$)', re.I)
MAX_DOC_BYTES = 400_000


def doc_texts(repo, raw=False):
    """Documentation files of the repository (README, Markdown, reStructuredText, AsciiDoc), vendored folders skipped.
    Image references are removed (docs_clean.strip_images, contamination hygiene) unless raw=True."""
    out = {}
    vend = vendored_dirs(repo) if repo and os.path.isdir(repo) else set()
    for root, dirs, files in os.walk(repo) if repo and os.path.isdir(repo) else []:
        rel = os.path.relpath(root, repo)
        dirs[:] = sorted(d for d in dirs if d.lower() not in SKIP_DIRS and not d.startswith('.')
                         and not is_vendored(os.path.normpath(os.path.join(rel, d)), vend))
        for f in sorted(files):
            p = os.path.join(root, f)
            if DOC_FILE.search(f) and os.path.getsize(p) <= MAX_DOC_BYTES:
                t = open(p, encoding='utf-8', errors='ignore').read()
                out[os.path.relpath(p, repo)] = t if raw else strip_images(t)
    return out


README_BASE = re.compile(r'^readme(?:[._ -](.+))?$', re.I)
ENGLISH = re.compile(r'^(en(?:[_-][a-z]{2})?|english)$', re.I)


def main_readme(docs):
    """(path, text) of the root README that describes the repository, from doc_texts' result; ('', '') if none.
    A repository may have translations (README.zh-CN.md, README_EN.md) or variants (README.txt): an English one
    if named so, else the untagged README, else any; among equals the longest. Chosen by file name only."""
    cands = []
    for p, t in docs.items():
        base, ext = os.path.splitext(p)
        if ext.lower() not in ('', '.md', '.markdown', '.rst', '.adoc', '.txt'):
            base = p
        m = README_BASE.match(base) if '/' not in p and os.sep not in p else None
        if m:
            tag = m.group(1) or ''
            rank = 0 if ENGLISH.match(tag) else 1 if not tag else 2
            cands.append((rank, -len(t.split()), p, t))
    if not cands:
        return '', ''
    _, _, p, t = min(cands)
    return p, t


def image_line(repo, cite, cache):
    """True when a fact's citation (path:line) is an image reference in a doc (alt text, caption, file name): the
    ground-truth image's own words, not the repository's (contamination hygiene)."""
    path, _, ln = cite.partition(':')
    if not ln.isdigit() or not path.lower().endswith(('.md', '.rst', '.adoc', '.txt', '.html', '.htm')):
        return False
    if path not in cache:
        try:
            cache[path] = open(os.path.join(repo, path), encoding='utf-8', errors='ignore').read().splitlines()
        except OSError:
            cache[path] = []
    lines = cache[path]
    i = int(ln) - 1
    if not 0 <= i < len(lines):
        return False
    line = lines[i]
    return bool(line.strip()) and strip_images(line).strip() != line.strip() and len(strip_images(line).strip()) < len(line.strip()) / 2


CODE_EXT = ('.py', '.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs', '.go', '.java', '.kt', '.scala', '.c', '.h', '.cc',
            '.cpp', '.hpp', '.cs', '.php', '.rb', '.rs', '.swift')
CONF_EXT = ('.yml', '.yaml', '.json', '.toml', '.ini', '.cfg', '.conf', '.env', '.properties', '.xml', '.tf', '.gradle')
MAX_FILES = 4000


def repo_files(repo):
    out = []
    vend = vendored_dirs(repo)  # vendored code is owned by no component
    for root, dirs, files in os.walk(repo):
        rel = os.path.relpath(root, repo)
        dirs[:] = sorted(d for d in dirs if d.lower() not in SKIP_DIRS and not d.startswith('.')
                         and not is_vendored(os.path.normpath(os.path.join(rel, d)), vend))
        for f in sorted(files):
            if f.lower().endswith(CODE_EXT + CONF_EXT):
                out.append(os.path.relpath(os.path.join(root, f), repo))
        if len(out) > MAX_FILES:
            break
    return out[:MAX_FILES]


def read_lines(repo, rel, cache):
    if rel not in cache:
        try:
            cache[rel] = open(os.path.join(repo, rel), encoding='utf-8', errors='ignore').read().splitlines()
        except OSError:
            cache[rel] = []
    return cache[rel]


def resolve_imports(repo, files, cache):
    """file -> set of files it imports, both within the read files."""
    by_path = {f: f for f in files}
    by_stem = {}
    for f in files:
        by_stem.setdefault(os.path.splitext(os.path.basename(f))[0].lower(), []).append(f)

    def by_suffix(parts, exts):
        tail = '/'.join(parts)
        # whole path components only: `import re` must not match store/core.py, nor `import io` audio.py
        hits = [f for f in files if any(f == tail + x or f.endswith('/' + tail + x) for x in exts)]
        return hits[:1]

    out = {}
    for f in files:
        ext = os.path.splitext(f)[1].lower()
        if ext not in CODE_EXT:
            continue
        d = os.path.dirname(f)
        targets = set()
        for line in read_lines(repo, f, cache):
            m = None
            if ext == '.py':
                m = re.match(r'\s*from\s+(\.*)([\w.]*)\s+import\s+([\w, ]+)|\s*import\s+([\w.]+)', line)
                if m:
                    dots, mod, names, plain = m.groups()
                    mods = [plain] if plain else [mod + ('.' + n.strip() if n.strip() else '') for n in (names or '').split(',')] + [mod]
                    for mm in mods:
                        parts = [p for p in mm.split('.') if p]
                        if not parts:
                            continue
                        if dots:
                            base = d
                            for _ in range(len(dots) - 1):
                                base = os.path.dirname(base)
                            cand = os.path.normpath(os.path.join(base, *parts))
                            hits = [cand + '.py', cand + '/__init__.py']
                            targets |= {h for h in hits if h in by_path}
                        else:
                            targets |= set(by_suffix(parts, ['.py', '/__init__.py']))
            elif ext in ('.js', '.jsx', '.ts', '.tsx', '.mjs', '.cjs'):
                for spec in re.findall(r'''(?:from\s+|require\s*\(\s*|import\s*\(\s*|import\s+)['"](\.{1,2}/[^'"]+)['"]''', line):
                    cand = os.path.normpath(os.path.join(d, spec))
                    for x in ('', '.js', '.jsx', '.ts', '.tsx', '.mjs', '/index.js', '/index.ts', '/index.tsx'):
                        if cand + x in by_path:
                            targets.add(cand + x)
                            break
            elif ext == '.go':
                for spec in re.findall(r'"([\w.\-/]+)"', line) if re.match(r'\s*(import\b|"|\w+\s+")', line) else []:
                    parts = spec.split('/')
                    for n in (2, 1):
                        if len(parts) >= n:
                            tail = '/'.join(parts[-n:])
                            hits = [g for g in files if g.endswith('.go') and (os.path.dirname(g) == tail or os.path.dirname(g).endswith('/' + tail))]
                            if hits:
                                targets |= set(hits)
                                break
            elif ext in ('.java', '.kt', '.scala'):
                m = re.match(r'\s*import\s+(?:static\s+)?([\w.]+)', line)
                if m:
                    targets |= set(by_suffix(m.group(1).split('.'), ['.java', '.kt', '.scala']))
            elif ext in ('.c', '.h', '.cc', '.cpp', '.hpp'):
                m = re.match(r'\s*#\s*include\s+"([^"]+)"', line)
                if m:
                    stem = os.path.splitext(os.path.basename(m.group(1)))[0].lower()
                    targets |= set(by_stem.get(stem, []))  # the header and its implementation file
            elif ext == '.php':
                for spec in re.findall(r'''(?:require|include)(?:_once)?\s*\(?\s*['"]([^'"]+\.php)['"]''', line):
                    targets |= set(by_stem.get(os.path.splitext(os.path.basename(spec))[0].lower(), []))
                m = re.match(r'\s*use\s+([\w\\]+)', line)
                if m:
                    targets |= set(by_suffix(m.group(1).split('\\'), ['.php']))
        targets.discard(f)
        if targets:
            out[f] = targets
    return out
