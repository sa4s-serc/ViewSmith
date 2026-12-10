"""Step A: the evidence. Code only, no model.

One numbered list in four parts, which the model must cite by number:
  D  documentation: the root README's text and the titles of the other documentation files
  F  folders, with their file counts (and their role in the named style, as a hint)
  C  configuration and infrastructure facts (indexing/config_facts.py)
  K  code facts of the cleaned inventory, ranked by a fixed score
"""
import math
import os
import re
from collections import Counter

from viewsmith.design import style_roles
from viewsmith.names import NATURE_TO_KINDS, not_element
from viewsmith.indexing.config_facts import collect
from viewsmith.repo import SKIP_DIRS, doc_texts, image_line, is_vendored, main_readme, vendored_dirs

README_WORDS = 1200
MAX_FOLDERS, MAX_CONFIG, MAX_CODE, MAX_DOCS = 60, 40, 50, 15

# Candidate score (step A). Counts enter as log(1 + n). Set by hand, then checked on the development funnel repos
# only (ablation: README and docs mentions matter most, relations help the top 15, config facts were
# neutral, and the wanted-kind bonus helped at 0.5 but hurt at 1.0).
RANK_WEIGHTS = {'readme': 1.0, 'docs': 0.5, 'degree': 0.5, 'files': 0.3, 'wanted': 0.5, 'config': 0.5}


def signals(pool, relations, wanted, repo):
    docs = doc_texts(repo)
    readme = '\n'.join(t for p, t in docs.items() if '/' not in p and p.lower().startswith('readme'))
    deg = Counter(k for r in relations for k in (r['source'], r['target']))
    out = {}
    for e in pool:
        rx = [re.compile(r'(?<![\w])' + re.escape(n) + r'(?![\w])', re.I) for n in e['names'] if len(n) >= 3]
        out[e['key']] = {'wanted': e['kind'] in wanted, 'readme': any(r.search(readme) for r in rx),
                         'docs': sum(any(r.search(t) for r in rx) for t in docs.values()),
                         'degree': deg[e['key']], 'files': len(e['files']), 'config': bool(e.get('config'))}
    return out


def score(s):
    return sum(w * (math.log1p(s[k]) if k in ('docs', 'degree', 'files') else float(s[k])) for k, w in RANK_WEIGHTS.items())


def folders(repo):
    """Folders at depth 1 to 3 with their file counts: every top-level folder, then the largest deeper ones."""
    out = []
    vend = vendored_dirs(repo)

    def keep(rel, dirs):
        return sorted(d for d in dirs if d.lower() not in SKIP_DIRS and not d.startswith('.')
                      and not is_vendored(os.path.normpath(os.path.join(rel, d)), vend))

    def count(root):  # files under root, skipping the same folders as the walk below
        n = 0
        for r, ds, fs in os.walk(root):
            ds[:] = keep(os.path.relpath(r, repo), ds)
            n += len(fs)
        return n

    for root, dirs, files in os.walk(repo):
        rel = os.path.relpath(root, repo)
        dirs[:] = keep(rel, dirs)
        depth = 0 if rel == '.' else rel.count(os.sep) + 1
        if 1 <= depth <= 3:
            out.append((rel, count(root)))
        if depth >= 3:
            dirs[:] = []
    top = [x for x in out if os.sep not in x[0]]
    deeper = sorted((x for x in out if os.sep in x[0]), key=lambda x: -x[1])
    return sorted((top + deeper)[:MAX_FOLDERS])


def atx_title(line):
    """The text of a Markdown heading: leading #s and an optional closing run of #s after a space go, so the #
    of C# or F# stays."""
    return re.sub(r'\s+#+\s*$', '', re.sub(r'^#+\s*', '', line)).strip()


def image_only(repo, e, cache):
    """A fact cited only from image lines of the docs (alt text, caption, file name of a picture) is the picture's
    words, not the repository's: it is left out of the evidence (contamination hygiene)."""
    cites = [f for f in e.get('files', []) if ':' in f]
    return bool(cites) and all(image_line(repo, f, cache) for f in cites)


def evidence(repo, inv, spec):
    """Returns (evidence, readme text, all docs, config facts). evidence = {'D': [...], 'F': [...], 'C': [...],
    'K': [...]}, each item a (label, text) pair."""
    cache = {}
    docs = doc_texts(repo)
    readme_path, readme = main_readme(docs)
    D = [('README', ' '.join(readme.split()[:README_WORDS]))] if readme else []
    for p, t in sorted(docs.items(), key=lambda x: (-len(x[1]), x[0]))[:MAX_DOCS]:
        if p == readme_path:
            continue
        title = next((atx_title(l) for l in t.splitlines() if l.startswith('#')), '')
        D.append((p, title[:80]))
    fam = style_roles.family(spec)  # the folder's role in the named style, as a hint
    F = [(f'{p}/ ({n} files)' + (f' [{style_roles.hint(p, fam)}]' if style_roles.hint(p, fam) else ''), '')
         for p, n in folders(repo)]
    cf = collect(repo)
    vend = vendored_dirs(repo)
    C = [(f'{v["names"][0]} ({max(v["kinds"], key=v["kinds"].get)}; {sorted(v["how"])[0]}; {v["files"][0]})', '')
         for v in list(cf.elements.values())
         if not not_element(v['names'][0], config=True) and not is_vendored(v['files'][0], vend)][:MAX_CONFIG]
    wanted = {'actor'}
    for n in str(spec.get('Components Nature', '')).split(','):
        wanted |= NATURE_TO_KINDS.get(n.strip(), set())
    pool = [e for e in inv['elements'] if e['verified'] and not image_only(repo, e, cache)
            and not not_element(e['names'][0]) and not is_vendored(e['files'][0], vend)]
    sig = signals(pool, inv['relations'], wanted, repo)
    pool.sort(key=lambda e: (-score(sig[e['key']]), e['key']))
    K = [(f'{e["names"][0]} ({e["kind"]}; {e["files"][0].split(":")[0]})', '') for e in pool[:MAX_CODE]]
    return {'D': D, 'F': F, 'C': C, 'K': K}, readme, docs, cf


def evidence_text(ev):
    out = []
    for tag, items in ev.items():
        if not items:
            continue
        head = {'D': 'Documentation', 'F': 'Folders', 'C': 'Configuration and infrastructure facts',
                'K': 'Code facts (most documented and connected first)'}[tag]
        out.append(f'## {head}')
        for i, (a, b) in enumerate(items, 1):
            out.append(f'{tag}{i}. {a}' + (f': {b}' if b else ''))
    return '\n'.join(out)


def haystack(repo, inv, docs, cf):
    hay = ' '.join([*docs.values(), ' '.join(p for p, _ in folders(repo)).replace('/', ' '),
                    ' '.join(n for v in cf.elements.values() for n in v['names']),
                    ' '.join(n for e in inv['elements'] for n in e['names'])])
    return re.sub(r'([a-z])([A-Z])', r'\1 \2', hay).lower()
