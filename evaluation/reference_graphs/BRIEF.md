# Reader brief: converting an architecture diagram image into a graph

You are a reader, not an evaluator. You get one architecture diagram (an image) and write down **exactly what it
shows** as a graph: its components, its boundaries and layers, and its arrows. The graph is later used as the
reference for scoring generated views automatically, so it must be faithful, complete and free of outside knowledge.

The conversion follows R2ABench (arXiv 2604.06683): nodes are the indivisible components, boundaries and layers form a
hierarchy above them, and edges are directed relations. Your graph is checked against the image afterwards (by a
second reader or a verifier), so do not guess what anyone else will write; write what you see.

## What to write

One JSON file per image, with exactly this structure (nothing else in the file):

```json
{
  "key": "<repository key given to you>",
  "title": "<title text of the diagram, or null>",
  "nodes":  [ {"id": "n1", "label": "...", "kind": "service", "group": "g1", "label_visible": true, "note": ""} ],
  "groups": [ {"id": "g1", "label": "...", "parent": null} ],
  "edges":  [ {"from": "n1", "to": "n2", "label": "...", "direction": "forward", "step": null} ],
  "ignored":   ["short description of each thing you left out on purpose"],
  "uncertain": ["short description of anything you could not read or decide"]
}
```

## Nodes (the components)

- A node is one component the diagram draws as a unit: a service, application, server, database, queue, external
  system, user or actor, device, cloud resource, class, function, package, and so on. If it is drawn, it is a node,
  even a minor one.
- `label`: the text written on or next to the component, copied as written (keep the spelling, join several lines
  with a space). If the component is a product logo with its name written beside it, the label is that name.
- A component with **no visible text** (a person icon, an unlabelled box) is still a node: set `label_visible` to
  false and give it a short name in square brackets. If the icon is a **recognisable product or service icon** (a cloud
  provider's service icon, a technology logo), name the product: `[BigQuery icon]`, `[Kubernetes logo]`. Otherwise
  describe what it is: `[user icon]`, `[server icon]`, `[unlabelled box]`. Do not describe only its shape or colour.
- `kind`: one of `actor`, `client`, `server`, `database`, `queue`, `external_service`, `service`, `subsystem`,
  `package`, `class`, `function`, `technology`, `deployment_resource`, `device`. It only helps to redraw the graph; choose the
  closest and do not agonise.
- `group`: the id of the **innermost** group (boundary) that encloses the node, or null.
- Several identical stacked or repeated icons drawn as one symbol are one node. Icons drawn separately with their own
  labels are separate nodes.

## Groups (boundaries, layers, containers)

- A group is a box, outline or band that **encloses other components**: a cloud or account boundary, a network, a
  subnet, a cluster, a layer, a package, a "host" box, a swim-lane.
- `label`: its title text (or `[unlabelled boundary]`).
- `parent`: the id of the group that encloses it, or null. Nest as the diagram nests.
- A labelled box that encloses nothing is a node, not a group. A box that encloses exactly one component and adds no
  meaning of its own (just a frame around it) is not a group either.

## Edges (arrows and lines between components)

- One edge per connection between two components, from the component where the arrow starts to the component where
  the arrowhead is. A line that fans out to two targets is two edges.
- `direction`: `forward` (one arrowhead, pointing to `to`), `both` (arrowheads at both ends), or `none` (a plain line;
  then `from` and `to` are in reading order).
- `label`: the text written on or beside the arrow, copied as written, or an empty string.
- `step`: if the arrow carries a step number (1, 2, 3, A1 ...), the number as an integer when it is a plain number,
  otherwise null; the number's text stays in the label too.
- An endpoint can be a **group id** when the arrow clearly starts or ends at a boundary, not at a component inside.
- Do not connect two components because they are close or aligned. Only drawn lines and arrows are edges.

## What to leave out (and list under `ignored`)

**Small annotation icons are ignored.** An icon that only decorates a box or a boundary title is not a component:
badges and status marks, the small shield or table icons beside a subnet title, the symbol in the corner of a
boundary, a bullet-sized logo next to a heading. A component is an icon or box that stands on its own, has a label,
or has arrows attached. List every ignored icon under `ignored`.

The diagram's title and subtitle (record the title in `title`), legends and keys, a provider logo that only brands the
picture (for example a cloud logo in a corner), screenshots and photographs, callout notes, page numbers, watermarks,
purely decorative shapes. If you are unsure whether something is part of the system or decoration, include it as a
node and mention it in `uncertain`.

## Rules

- Write what the diagram shows. Do not add components, links or labels from your own knowledge of the system, the
  technology or the repository, and do not "fix" the diagram.
- Do not open any file except the image you are given and this brief. In particular do not look at generated views,
  repository files or other readers' output.
- Every `from`, `to` and `group` value must be an id that exists. Ids are `n1, n2, ...` for nodes and `g1, g2, ...`
  for groups.
- If text is too small or blurred to read, write your best reading and add a line to `uncertain`.
- Work in this order: first list every component and boundary, then draw the edges, then re-check the image for
  anything you missed (small icons, thin lines, arrows hidden behind boxes).
- When finished, check that the file is valid JSON and reply with only the key, the numbers of nodes, groups and
  edges, and the number of `uncertain` entries.
