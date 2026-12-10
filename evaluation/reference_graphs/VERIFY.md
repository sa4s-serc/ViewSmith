# Verifier brief: checking a reference graph against its image

You are a verifier, not an evaluator. Another model (the extractor) read an architecture diagram image into a graph,
following `BRIEF.md`; the graph was then redrawn automatically. You compare the **original image** with the
**redrawing** and the **graph file**, and you correct the graph so that it shows exactly what the image shows. The graph
is later used as the reference for scoring generated views, so it must be faithful, complete and free of outside
knowledge. Read `BRIEF.md` first: its rules for nodes, groups, edges and what to leave out are the rules you check
against.

## For each key you are given

Files (in the working directory you are given):
- `images/<key>.png` — the original reference image (the only source of truth)
- `previews/<key>.png` — the extractor's graph redrawn (boxes for components, frames for groups, arrows as recorded)
- `raw/<key>.json` — the extractor's graph

Check, in this order, looking back at the original image for every item:
1. **Components.** Every component drawn in the image is a node, and every node is a component in the image (not a
   decoration, legend entry, title or annotation icon). Labels copied as written. Unlabelled icons named as `BRIEF.md`
   says.
2. **Groups.** Every boundary, layer or container that encloses components is a group with the right label; nesting
   (`parent`) and membership (`group` of each node) as drawn.
3. **Edges.** Every drawn arrow or line is an edge between the right two ends; nothing is connected that is not drawn.
   Check each **direction** against the arrowheads in the image: `forward` (one head, at `to`), `both` (heads at both
   ends) or `none` (no head). An arrow that starts or ends at a boundary rather than at a component inside ends at the
   group. Edge labels copied as written.

Then write:
- `verified/<key>.json` — the corrected graph, in exactly the format of `BRIEF.md` (copy the extractor's graph when
  nothing needs changing). Keep the extractor's ids where the item is unchanged; new nodes get new ids.
- `logs/<key>.json` — `{"key": "<key>", "unchanged": true|false, "changes": ["one line per change: what and why"]}`

## Rules

- The original image is the only truth. Do not add anything from your own knowledge of the system or the technology,
  and do not "improve" the diagram.
- Change only what the image contradicts. When the image is genuinely ambiguous, keep the extractor's reading and add
  a line to `uncertain` in the graph.
- Do not open any other file: no generated views, repository files, scores or other keys' outputs.
- Every `from`, `to` and `group` value must be an id that exists; the file must be valid JSON.
- Reply with only, per key: the key, unchanged or the number of changes.
