"""Reference graphs for the sample: an extractor reads each reference image into a graph (BRIEF.md), the graph is
redrawn, and a verifier of another model compares the image with the redrawing and the graph and corrects the graph
(VERIFY.md). Both see only the reference image (and, for the verifier, the extractor's graph and its redrawing): no
generated view, repository file or score. The graphs are fixed before any generated view is scored.

prepare   <work>/images/<key>.png (the reference image as plain PNG pixels, at most 4096 px a side, as the judge sees
          it), the two briefs, and slices.json (which keys each extractor/verifier agent takes)
preview   for every <work>/raw/<key>.json: checks it (reference_to_view.validate) and draws <work>/previews/<key>.png
finalize  checks every <work>/verified/<key>.json, copies them to the reference folder (--out), and compares each with
          the two-reader graph of the same image where one exists (reader_agreement.compare)

Usage: python -m evaluation.reference_graphs.extract prepare WORK [--sample ...] [--refs data/ground_truth/images] [--per-agent 10]
       python -m evaluation.reference_graphs.extract preview WORK
       python -m evaluation.reference_graphs.extract finalize WORK --out evaluation/reference_graphs/sample
"""
import argparse
import json
import os
import shutil
import subprocess
import sys

from ..judge.build_batch import reference_images, save_pixels
from .reader_agreement import compare
from .reference_to_view import validate

HERE = os.path.dirname(os.path.abspath(__file__))
READER_GRAPHS = 'data/ground_truth/reference_graphs'  # the two-reader graphs of the 38 former dev repositories


def q(s):
    return '"' + str(s).replace('\\', '\\\\').replace('"', '\\"') + '"'


def to_dot(g):
    """The graph redrawn: groups as clusters, components as boxes, arrows with their direction and label; an arrow to
    a group ends at the group's border."""
    kids = {}
    for n in g['nodes']:
        kids.setdefault(n.get('group'), []).append(('n', n))
    for x in g['groups']:
        kids.setdefault(x.get('parent'), []).append(('g', x))
    anchor = {}
    out = ['digraph G {', '  compound=true; rankdir=LR; node [shape=box, fontname="Helvetica"];']

    def emit(parent, pad):
        for t, x in kids.get(parent, []):
            if t == 'n':
                out.append(f'{pad}{q(x["id"])} [label={q(x["label"])}];')
            else:
                out.append(f'{pad}subgraph {q("cluster_" + x["id"])} {{ label={q(x["label"])};')
                out.append(f'{pad}  {q(x["id"] + "_anchor")} [shape=point, style=invis];')
                anchor[x['id']] = x['id'] + '_anchor'
                emit(x['id'], pad + '  ')
                out.append(f'{pad}}}')
    emit(None, '  ')
    for e in g['edges']:
        a, b = anchor.get(e['from'], e['from']), anchor.get(e['to'], e['to'])
        attrs = [f'label={q(e.get("label", ""))}', f'dir={ {"forward": "forward", "both": "both", "none": "none"}[e["direction"]]}']
        if e['from'] in anchor:
            attrs.append(f'ltail={q("cluster_" + e["from"])}')
        if e['to'] in anchor:
            attrs.append(f'lhead={q("cluster_" + e["to"])}')
        out.append(f'  {q(a)} -> {q(b)} [{", ".join(attrs)}];')
    out.append('}')
    return '\n'.join(out)


def prepare(a):
    keys = sorted(json.load(open(a.sample, encoding='utf-8'))['sample'])
    refs = reference_images(a.refs)
    for d in ('images', 'raw', 'previews', 'verified', 'logs'):
        os.makedirs(os.path.join(a.work, d), exist_ok=True)
    for k in keys:
        save_pixels(refs[k], os.path.join(a.work, 'images', k + '.png'), 4096)
    shutil.copy(os.path.join(HERE, 'BRIEF.md'), os.path.join(a.work, 'BRIEF.md'))
    shutil.copy(os.path.join(HERE, 'VERIFY.md'), os.path.join(a.work, 'VERIFY.md'))
    slices = [keys[i:i + a.per_agent] for i in range(0, len(keys), a.per_agent)]
    json.dump({'keys': keys, 'slices': slices}, open(os.path.join(a.work, 'slices.json'), 'w'), indent=1)
    print(f'{len(keys)} images in {a.work}/images; {len(slices)} slices of at most {a.per_agent}')


def preview(a):
    raw = sorted(f[:-5] for f in os.listdir(os.path.join(a.work, 'raw')) if f.endswith('.json'))
    problems = {}
    for k in raw:
        g = json.load(open(os.path.join(a.work, 'raw', k + '.json'), encoding='utf-8'))
        errs = validate(g)
        if errs:
            problems[k] = errs
            continue
        r = subprocess.run(['dot', '-Tpng', '-o', os.path.join(a.work, 'previews', k + '.png')], input=to_dot(g),
                           text=True, capture_output=True, timeout=120)
        if r.returncode:
            problems[k] = [r.stderr.strip()[:200]]
    print(f'{len(raw) - len(problems)} previews drawn; {len(problems)} graphs to fix: {problems}')
    if problems:
        sys.exit(1)


def finalize(a):
    keys = json.load(open(os.path.join(a.work, 'slices.json')))['keys']
    missing = [k for k in keys if not os.path.exists(os.path.join(a.work, 'verified', k + '.json'))]
    if missing:
        sys.exit(f'{len(missing)} images not verified yet: {missing}')
    bad = {k: e for k in keys for e in [validate(json.load(open(os.path.join(a.work, 'verified', k + '.json'))))] if e}
    if bad:
        sys.exit(f'verified graphs with problems: {bad}')
    os.makedirs(a.out, exist_ok=True)
    changed, agree = 0, {}
    for k in keys:
        shutil.copy(os.path.join(a.work, 'verified', k + '.json'), os.path.join(a.out, k + '.json'))
        log = os.path.join(a.work, 'logs', k + '.json')
        changed += bool(os.path.exists(log) and not json.load(open(log)).get('unchanged', False))
        rg = os.path.join(READER_GRAPHS, k + '.json')
        if os.path.exists(rg):
            agree[k] = compare(json.load(open(rg)), json.load(open(os.path.join(a.out, k + '.json'))))
    json.dump(agree, open(os.path.join(a.out, '_agreement_with_reader_graphs.json'), 'w'), indent=1)
    print(f'{len(keys)} reference graphs in {a.out}; the verifier changed {changed}')
    if agree:
        for m in ('node_f1', 'edge_f1', 'group_f1'):
            v = [x[m] for x in agree.values() if x.get(m) is not None]
            print(f'  agreement with the two-reader graphs on {len(agree)} images: mean {m} '
                  f'{sum(v) / len(v):.3f}' if v else f'  {m}: none')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd', required=True)
    p = sub.add_parser('prepare')
    p.add_argument('work')
    p.add_argument('--sample', default='dataset/split/sample.json')
    p.add_argument('--refs', default='data/ground_truth/images')
    p.add_argument('--per-agent', type=int, default=10)
    v = sub.add_parser('preview')
    v.add_argument('work')
    f = sub.add_parser('finalize')
    f.add_argument('work')
    f.add_argument('--out', default='evaluation/reference_graphs/sample')
    a = ap.parse_args()
    {'prepare': prepare, 'preview': preview, 'finalize': finalize}[a.cmd](a)


if __name__ == '__main__':
    main()
