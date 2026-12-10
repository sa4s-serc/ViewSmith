"""Step D of the proposed approach: ground the proposed components in the repository. Code only, no model.

For each component from step C:
- files: the code files it owns (owners: cited and name-matching folders, cited code and config facts);
  infrastructure owns no files, it is grounded when code, config or docs name it;
- mentioned: a distinctive word of its name appears in the docs, folder names, config facts or code facts.
Decisions (no model, no loop back to step C):
1. drop a component with a generic name only (Component, System, Module ...);
2. drop a component that owns no files and is not mentioned anywhere (users, actors are kept: docs rarely name them);
3. missed parts: a folder holding at least MISSED_SHARE of the repository's code files that no component owns becomes
   a component itself (named after the folder), when the contract allows package-like types and the size band has room.
Returns the grounded components and a record of every decision.
"""
import os, re
from collections import Counter

from viewsmith.design.evidence_builder import haystack
from viewsmith.names import SIZE, merge_key, name_words
from viewsmith.repo import CODE_EXT, repo_files

GENERIC = {'component', 'components', 'system', 'module', 'modules', 'service', 'services', 'application', 'app',
           'other', 'misc', 'main', 'core'}
MISSED_SHARE, MISSED_MIN = 0.15, 5
FOLDER_TYPES = ('layer', 'package', 'subsystem')  # code folders only where the view is about code structure
ASSET_DIRS = {'js', 'css', 'public', 'static', 'assets', 'test', 'tests', 'spec', 'docs', 'doc', 'scripts', 'examples',
              'example', 'samples', 'sample', 'vendor', 'third_party', 'lib', 'libs', 'build', 'dist', 'bin', 'tools'}

INFRA = {'database', 'queue', 'external_service', 'external_system', 'data_store', 'technology', 'server',
         'deployment_resource'}


def owners(comps, ev, files):
    """file -> component index (deepest folder wins; directly cited files win over folders)."""
    folders = []  # (prefix, component)
    for i, c in enumerate(comps):
        if c['type'] in INFRA or c['type'] == 'actor':
            continue  # infrastructure and users are used by code, they do not own code 
        ws = name_words(c)
        if c.get('folder'):  # added by step D for a missed folder
            folders.append((c['folder'], i))
        for e in c['evidence']:
            if e[0] == 'F' and 0 < int(e[1:]) <= len(ev['F']):
                folders.append((ev['F'][int(e[1:]) - 1][0].split('/ (')[0], i))
        for lab, _ in ev['F']:
            p = lab.split('/ (')[0]
            base = set(re.findall(r'[a-z0-9]+', os.path.basename(p).lower()))
            if base & ws:
                folders.append((p, i))
    direct = {}
    for i, c in enumerate(comps):
        if c['type'] in INFRA or c['type'] == 'actor':
            continue
        for e in c['evidence']:
            if e[0] in 'KC' and 0 < int(e[1:]) <= len(ev[e[0]]):
                m = re.search(r';\s*([^;()]+?)(:\d+)?\)$', ev[e[0]][int(e[1:]) - 1][0])
                if m:
                    direct.setdefault(m.group(1).strip(), i)
    own = {}
    for f in files:
        if f in direct:
            own[f] = direct[f]; continue
        best = max(((len(p), i) for p, i in folders if f.startswith(p + '/')), default=None)
        if best:
            own[f] = best[1]
    return own


def generic(name):
    ws = re.findall(r'[a-z0-9]+', name.lower())
    if not ws:
        return not re.search(r'\w', name)  # blank or punctuation only; a name in another script (用户界面) is not generic
    return all(w in GENERIC for w in ws)


def ground(comps, ev, repo, inv, docs, cf, spec, allowed_types):
    files = repo_files(repo)
    own = owners(comps, ev, files)
    hay = haystack(repo, inv, docs, cf)
    count = Counter(own.values())
    kept, log = [], []
    for i, c in enumerate(comps):
        ws = name_words(c)
        mentioned = any(re.search(rf'\b{re.escape(w)}', hay) for w in ws)
        c = dict(c, files=count.get(i, 0), mentioned=mentioned)
        if generic(c['name']):
            log.append({'drop': c['name'], 'why': 'generic name'}); continue
        if not c['files'] and not mentioned and c['type'] not in ('actor',):
            log.append({'drop': c['name'], 'why': 'no files and not named in docs, folders, config or code'}); continue
        c['ground'] = 'files' if c['files'] else ('actor' if c['type'] == 'actor' and not mentioned else 'mentioned')
        kept.append(c)
    # Duplicates. Two kept components are one when their names are the
    # same after vendor prefixes and plurals are removed ('Azure Key Vault' = 'Key Vault'), or when they cite mostly the
    # same specific evidence. The one with more votes keeps its name; evidence and files are joined.
    merged = []
    for c in sorted(kept, key=lambda c: -c.get('votes', 0)):
        ea = {e for e in c.get('evidence', []) if e != 'D1'}
        twin = None
        for m in merged:
            em = {e for e in m.get('evidence', []) if e != 'D1'}
            if (merge_key(c['name']) == merge_key(m['name']) or
                    (len(ea & em) >= 2 and len(ea & em) / len(ea | em) >= 0.5 and c['type'] == m['type'])):
                twin = m; break
        if twin is None:
            merged.append(c); continue
        twin['evidence'] = sorted(set(twin.get('evidence', [])) | set(c.get('evidence', [])))
        twin['variants'] = sorted(set(twin.get('variants', [])) | set(c.get('variants', [c['name']])))
        twin['files'] = twin.get('files', 0) + c.get('files', 0)
        log.append({'merge': c['name'], 'into': twin['name'], 'why': 'same name without vendor prefix, or same evidence'})
    kept = [c for c in kept if any(c is m for m in merged)]
    # missed parts: big folders nobody owns
    code = [f for f in files if f.lower().endswith(CODE_EXT)]
    hi = int(re.findall(r'\d+', SIZE.get(str(spec.get('Granularity', '')).strip(), '8 to 16'))[-1])
    ftype = next((t for t in FOLDER_TYPES if t in allowed_types), None)
    high = str(spec.get('Granularity', '')).strip() == 'high'  # high level shows no code, so no code folders
    if code and ftype and not high:
        unowned = Counter(f.split('/')[0] if f.count('/') < 2 else '/'.join(f.split('/')[:2])
                          for f in code if f not in own and '/' in f)
        for folder, n in unowned.most_common():
            if n < max(MISSED_MIN, MISSED_SHARE * len(code)) or len(kept) >= hi:
                break
            name = os.path.basename(folder).replace('_', ' ').replace('-', ' ').title()
            if os.path.basename(folder).lower() in ASSET_DIRS or len(name) < 3 or generic(name) or any(name.lower() == k['name'].lower() for k in kept):
                continue
            kept.append({'name': name, 'type': ftype, 'responsibility': f'code in {folder}/', 'votes': 0, 'folder': folder,
                         'evidence': [], 'variants': [name], 'files': n, 'mentioned': True, 'ground': 'missed folder'})
            log.append({'add': name, 'why': f'{n} of {len(code)} code files in {folder}/ owned by no component'})
    return kept, log
