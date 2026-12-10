"""Layout lint: measures the readability defects of a Graphviz layout, with no model and no ground truth.

Input: a .dot file (any Graphviz source). It is laid out with `dot -Tjson`, and these are counted from the coordinates:
  crossings        pairs of edges that cross (edges sharing an endpoint are not compared)
  edge_through     edges passing through a node that is not one of their endpoints
  cluster_through  edges passing through a cluster that contains neither endpoint
  detached_labels  edge labels whose box is more than MARGIN points from their own edge
  label_on_node    edge labels overlapping a node
  node_overlaps    pairs of overlapping nodes
  aspect           how far the drawing is from a readable page shape (0 up to 2:1)

The criteria are the classic graph-drawing aesthetics (Purchase 1997, 2002: crossings first; node-edge overlap;
label association), not anything learned from the dataset. The renderer joins each detached label to its edge with
Graphviz's `decorate` line in the final drawing. Nodes and edges inside a cluster named "Legend" are ignored.

penalty() folds them into one number; the renderer lays out a fixed list of variants and keeps the lowest penalty
(ties: the earlier variant). Usage: python layout_lint.py <file.dot>   (prints the metrics as JSON)
"""
import json
import math
import re
import subprocess
import sys

WEIGHTS = {'crossings': 1.0, 'edge_through': 2.0, 'detached_labels': 2.0, 'label_on_node': 1.0,
           'node_overlaps': 3.0, 'cluster_through': 0.5, 'aspect': 1.0}
MARGIN = 12.0  # points: the largest gap allowed between an edge label's box and its own edge


def norm_label(t):
    return re.sub(r'(\\n|\\l|\\r|\s)+', ' ', str(t)).strip()


def layout(dot_path):
    r = subprocess.run(['dot', '-Tjson', dot_path], capture_output=True, text=True, timeout=120)
    if r.returncode:
        raise RuntimeError(r.stderr[-300:])
    return json.loads(r.stdout)


def _pts(s):
    return [tuple(map(float, p.split(','))) for p in s.split()]


def spline(pos):
    """Graphviz edge pos 'e,x,y s,x,y p0 p1 p2 p3 ...' (cubic Bezier chain) -> sampled polyline. A merged edge
    (concentrate=true) has several such chains separated by ';': they are sampled one after another."""
    if ';' in pos:
        return [q for part in pos.split(';') if part.strip() for q in spline(part)]
    ctrl = [p for p in pos.split() if not p.startswith(('e,', 's,'))]
    c = _pts(' '.join(ctrl))
    out = []
    for i in range(0, len(c) - 3, 3):
        p0, p1, p2, p3 = c[i:i + 4]
        for k in range(0 if i == 0 else 1, 9):
            t = k / 8
            a, b, cc, d = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
            out.append((a * p0[0] + b * p1[0] + cc * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + cc * p2[1] + d * p3[1]))
    return out or c


def _ccw(a, b, c):
    return (c[1] - a[1]) * (b[0] - a[0]) - (b[1] - a[1]) * (c[0] - a[0])


def _cross(p, q, r, s):
    d1, d2, d3, d4 = _ccw(r, s, p), _ccw(r, s, q), _ccw(p, q, r), _ccw(p, q, s)
    return d1 * d2 < 0 and d3 * d4 < 0


def polylines_cross(a, b):
    for i in range(len(a) - 1):
        for j in range(len(b) - 1):
            if _cross(a[i], a[i + 1], b[j], b[j + 1]):
                return True
    return False


def _seg_dist(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    L = dx * dx + dy * dy
    t = 0 if L == 0 else max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / L))
    return math.hypot(p[0] - a[0] - t * dx, p[1] - a[1] - t * dy)


def _inside(p, box, shrink=4.0):
    x0, y0, x1, y1 = box
    return x0 + shrink < p[0] < x1 - shrink and y0 + shrink < p[1] < y1 - shrink


def measure(g):
    objs = g.get('objects', [])
    legend = set()
    clusters = []  # (bbox, member node ids)
    for o in objs:
        if 'bb' in o and str(o.get('name', '')).startswith('cluster'):
            bb = tuple(map(float, o['bb'].split(',')))
            members = set(o.get('nodes', []))
            if o.get('name') == 'cluster_Legend':  # the renderer's legend only, not a group named '... Legend'
                legend |= members
            else:
                clusters.append((bb, members))
    nodes = {}
    for o in objs:
        if 'pos' in o and 'width' in o and o['_gvid'] not in legend:
            x, y = map(float, o['pos'].split(','))
            w, h = float(o['width']) * 72, float(o['height']) * 72
            nodes[o['_gvid']] = (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    edges = []
    for e in sorted(g.get('edges', []), key=lambda e: e['_gvid']):
        if e['tail'] in legend or e['head'] in legend or 'pos' not in e:
            continue
        edges.append({'t': e['tail'], 'h': e['head'], 'pl': spline(e['pos']), 'label': e.get('label', ''),
                      'lp': tuple(map(float, e['lp'].split(','))) if e.get('lp') else None,
                      'fs': float(e.get('fontsize', 14))})
    m = dict.fromkeys(WEIGHTS, 0)
    m['detached'] = []  # normalised label texts of edges whose label is detached
    for i in range(len(edges)):
        for j in range(i + 1, len(edges)):
            a, b = edges[i], edges[j]
            if {a['t'], a['h']} & {b['t'], b['h']}:
                continue
            m['crossings'] += polylines_cross(a['pl'], b['pl'])
    for e in edges:
        ends = {e['t'], e['h']}
        if any(any(_inside(p, box) for p in e['pl'][1:-1]) for nid, box in nodes.items() if nid not in ends):
            m['edge_through'] += 1
        for bb, members in clusters:
            if not ends & members and any(_inside(p, bb) for p in e['pl'][1:-1]):
                m['cluster_through'] += 1
        if e['lp'] and e['label']:
            html = re.search(r'WIDTH="(\d+)"\s+HEIGHT="(\d+)"', str(e['label']))  # PlantUML's fixed-size label tables
            if html:
                half, hh = int(html.group(1)) / 2, int(html.group(2)) / 2
            else:
                text = str(e['label']).replace('\\n', '\n').split('\n')
                half = max(len(t) for t in text) * e['fs'] * 0.3
                hh = len(text) * e['fs'] * 0.6
            box = (e['lp'][0] - half, e['lp'][1] - hh, e['lp'][0] + half, e['lp'][1] + hh)
            gap = min(math.hypot(max(box[0] - p[0], 0, p[0] - box[2]), max(box[1] - p[1], 0, p[1] - box[3])) for p in e['pl'])
            if gap > MARGIN:
                m['detached_labels'] += 1
                m['detached'].append(norm_label(e['label']))
            lbox = box
            if any(lbox[0] < b[2] and b[0] < lbox[2] and lbox[1] < b[3] and b[1] < lbox[3] for b in nodes.values()):
                m['label_on_node'] += 1
    boxes = list(nodes.values())
    for i in range(len(boxes)):
        for j in range(i + 1, len(boxes)):
            a, b = boxes[i], boxes[j]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                m['node_overlaps'] += 1
    bb = tuple(map(float, g.get('bb', '0,0,1,1').split(',')))
    w, h = max(bb[2] - bb[0], 1), max(bb[3] - bb[1], 1)
    m['aspect'] = round(max(0.0, abs(math.log2(w / h)) - 1.0) * 3, 2)
    m['width_in'], m['height_in'] = round(w / 72, 1), round(h / 72, 1)
    m['edges'], m['nodes'] = len(edges), len(nodes)
    return m


def penalty(m):
    return round(sum(WEIGHTS[k] * m[k] for k in WEIGHTS), 2)


if __name__ == '__main__':
    m = measure(layout(sys.argv[1]))
    print(json.dumps({**m, 'penalty': penalty(m)}))
