"""Reads the subset of PlantUML that component-style reference views use (R2ABench's ad.puml files) into the reader
graph format (BRIEF.md), so a reader's graph can be compared with an independently made, annotator-checked conversion.

Handled: containers opened with `{` (package, rectangle, node, cloud, folder, frame, database, ...), leaf declarations
(`rectangle|component|database|node|cloud|queue|actor|artifact|storage|interface|usecase|file|label "Label" as Alias`),
arrows (`-->`, `->`, `..>`, `<-->`, `--`, with an optional `: label`). Not handled: ports, notes, skinparam, includes.

Usage: python plantuml_to_graph.py <file.puml> <out.json> [key]
"""
import json
import re
import sys

KW = r'(?:package|rectangle|component|database|node|cloud|queue|actor|artifact|storage|interface|usecase|file|folder|frame|label|collections|boundary|entity|control|agent|card|stack|hexagon)'
DECL = re.compile(rf'^\s*(?P<kw>{KW})\s+(?:"(?P<q>[^"]+)"|(?P<bare>[\w.]+))(?:\s+as\s+(?P<alias>[\w.]+))?\s*(?P<open>\{{)?\s*$', re.I)
DECL_ALIAS_FIRST = re.compile(rf'^\s*(?P<kw>{KW})\s+(?P<alias>[\w.]+)\s+as\s+"(?P<q>[^"]+)"\s*(?P<open>\{{)?\s*$', re.I)
ARROW = re.compile(r'^\s*(?P<a>[\w.]+|"[^"]+")\s*(?P<l><)?(?P<line>[-.]+)(?:\[[^\]]*\])?(?P<r>>)?\s*(?P<b>[\w.]+|"[^"]+")\s*(?::\s*(?P<label>.*))?$')
KIND = {'database': 'database', 'queue': 'queue', 'actor': 'actor', 'cloud': 'external_service', 'node': 'server',
        'storage': 'database', 'interface': 'service', 'package': 'package'}


def clean(s):
    return re.sub(r'\s+', ' ', s.replace('\\n', ' ').replace('\\r', ' ')).strip()


def parse(text, key=None):
    nodes, groups, edges, stack, alias = [], [], [], [], {}
    for raw in text.splitlines():
        line = raw.split("'", 1)[0] if raw.lstrip().startswith("'") else raw
        if not line.strip() or line.strip().startswith(('@', 'skinparam', 'left to right', 'top to bottom', 'title', '!')):
            continue
        if line.strip() == '}':
            if stack:
                stack.pop()
            continue
        m = DECL.match(line) or DECL_ALIAS_FIRST.match(line)
        if m:
            d = m.groupdict()
            label = clean(d.get('q') or d.get('bare') or d['alias'])
            al = d.get('alias') or label
            if d.get('open'):
                gid = f'g{len(groups) + 1}'
                groups.append({'id': gid, 'label': label, 'parent': stack[-1] if stack else None})
                alias[al] = gid; stack.append(gid)
            else:
                nid = f'n{len(nodes) + 1}'
                nodes.append({'id': nid, 'label': label, 'kind': KIND.get(d['kw'].lower(), 'service'),
                              'group': stack[-1] if stack else None, 'label_visible': True, 'note': ''})
                alias[al] = nid
            continue
        m = ARROW.match(line)
        if m and (m.group('r') or m.group('l') or m.group('line').count('-') + m.group('line').count('.') >= 2):
            a, b = m.group('a').strip('"'), m.group('b').strip('"')
            both = bool(m.group('l') and m.group('r'))
            if m.group('l') and not m.group('r'):
                a, b = b, a
            edges.append({'from': a, 'to': b, 'label': clean(m.group('label') or ''),
                          'direction': 'both' if both else ('forward' if (m.group('r') or m.group('l')) else 'none'),
                          'step': None})
    # resolve aliases; an unknown endpoint becomes a node
    for e in edges:
        for end in ('from', 'to'):
            if e[end] not in alias:
                nid = f'n{len(nodes) + 1}'
                nodes.append({'id': nid, 'label': e[end], 'kind': 'service', 'group': None, 'label_visible': True,
                              'note': 'declared only by an arrow'})
                alias[e[end]] = nid
            e[end] = alias[e[end]]
    return {'key': key, 'title': None, 'nodes': nodes, 'groups': groups, 'edges': edges, 'ignored': [], 'uncertain': []}


if __name__ == '__main__':
    g = parse(open(sys.argv[1], encoding='utf-8').read(), sys.argv[3] if len(sys.argv) > 3 else None)
    json.dump(g, open(sys.argv[2], 'w'), indent=1, ensure_ascii=False)
    print(len(g['nodes']), 'nodes,', len(g['groups']), 'groups,', len(g['edges']), 'edges')
