"""Builds a review page: the original reference image next to the graph each reader wrote, redrawn with the
viewsmith renderer, with the readers' notes. This is the cross-check R2ABench did by hand (component hierarchy,
layer assignment, relations, overall structure): look for missing boxes, wrong nesting, missing or reversed arrows.

Usage: python build_review.py <ref_graphs_dir> <images.json> <out_name> <reader> [<reader> ...] [--keys K1,K2,...]
Expects <dir>/<reader>/<key>.json and <dir>/render/<reader>/<key>.png (reference_to_view.py + render/icons.py).
Writes <dir>/<out_name>.html (images are referenced by absolute file:// path, so open it on this machine).
"""
import html, json, os, sys

args = sys.argv[1:]
keys_arg = None
if '--keys' in args:
    i = args.index('--keys'); keys_arg = args[i + 1].split(','); del args[i:i + 2]
D, IMG, OUT, READERS = args[0], json.load(open(args[1])), args[2], args[3:]
keys = keys_arg or sorted(IMG)
rows = []
for k in keys:
    gs = {r: json.load(open(f'{D}/{r}/{k}.json')) for r in READERS if os.path.exists(f'{D}/{r}/{k}.json')}
    if not gs:
        continue
    cols = [f'<div><b>Original</b><img src="file://{html.escape(IMG[k])}"></div>']
    notes = []
    for r, g in gs.items():
        png = f'{D}/render/{r}/{k}.png'
        names = {n['id']: n['label'] for n in g['nodes']} | {x['id']: f'[{x["label"]}]' for x in g['groups']}
        cols.append(f'<div><b>{html.escape(r)}</b> <small>{len(g["nodes"])} nodes · {len(g["groups"])} groups · {len(g["edges"])} edges</small>'
                    + (f'<img src="file://{html.escape(os.path.abspath(png))}">' if os.path.exists(png) else '<i>not rendered</i>') + '</div>')
        edges = '<br>'.join(html.escape(f'{names[e["from"]]} {"<->" if e["direction"] == "both" else "--" if e["direction"] == "none" else "->"} '
                                        f'{names[e["to"]]}' + (f'  "{e["label"]}"' if e['label'] else '')) for e in g['edges'])
        notes.append(f'<details><summary>{html.escape(r)}: edges, ignored, uncertain</summary><p>{edges}</p>'
                     f'<p><b>Ignored:</b> {html.escape("; ".join(g["ignored"]) or "-")}</p>'
                     f'<p><b>Uncertain:</b> {html.escape("; ".join(g["uncertain"]) or "-")}</p>'
                     + ('<p><b>Adjudicator decisions:</b></p><ul>' + ''.join(f'<li>{html.escape(d)}</li>' for d in g['decisions']) + '</ul>' if g.get('decisions') else '')
                     + '</details>')
    rows.append(f'<section><h3>{html.escape(k)}</h3><div class="pair" style="grid-template-columns:repeat({len(cols)},1fr)">'
                + ''.join(cols) + '</div>' + ''.join(notes) + '</section>')
open(f'{D}/{OUT}.html', 'w').write(
    '<!doctype html><meta charset="utf-8"><title>Reference graphs: review</title><style>'
    'body{font:14px system-ui;margin:20px;max-width:2000px}.pair{display:grid;gap:14px}'
    'img{width:100%;border:1px solid #ccc;display:block;margin-top:4px}section{border-top:2px solid #333;margin-top:28px}'
    'small{color:#666;font-weight:normal}</style><h2>Reference graphs: does each redrawn graph match the original?</h2>' + ''.join(rows))
print('wrote', f'{D}/{OUT}.html', len(rows), 'cases')
