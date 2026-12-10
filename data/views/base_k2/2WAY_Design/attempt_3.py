from graphviz import Digraph

dot = Digraph(
    comment="2WAY Project Architecture",
    format="png",
    graph_attr={
        "rankdir": "TB",
        "bgcolor": "white",
        "fontname": "Helvetica",
        "fontsize": "12",
        "label": "2WAY Design Project Architecture",
        "labelloc": "t",
        "labeljust": "center",
    },
)

# Title node
title = dot.node(
    "title",
    "2WAY Design Project\n(Project Landing Page / Metadata Hub)",
    shape="box",
    style="filled",
    fillcolor="#2F80ED",
    fontcolor="white",
    fontsize="14",
    penwidth="2",
)
dot.edge("title", "repo", style="invis")

# Repository node
repo = dot.node(
    "repo",
    "2WAY_Design\nRepository (Stub)",
    shape="box",
    style="filled",
    fillcolor="#E8F0FE",
    penwidth="2",
    fontname="Helvetica",
    fontsize="11",
)
dot.edge(repo, "README", label="contains", dir="forward", style="dashed", color="#555555", fontsize="9")
dot.edge(repo, "LICENSE", label="contains", dir="forward", style="dashed", color="#555555", fontsize="9")

# README node
readme = dot.node(
    "README",
    "README.md\n\nProject entry point\nLinks to external wiki\n(Whitepaper + FAQ)",
    shape="box",
    style="filled",
    fillcolor="#FFF7E6",
    penwidth="1",
    fontsize="10",
)
dot.edge(
    repo,
    readme,
    label="points to",
    style="dashed",
    color="#B8860B",
    fontsize="9",
    arrowhead="vee",
)

# External wiki
wiki = dot.node(
    "wiki",
    "External Wiki\n(github.com/2WAY/Design/wiki)",
    shape="cylinder",
    style="filled",
    fillcolor="#E6F7FF",
    penwidth="2",
    fontsize="11",
)
dot.edge(
    readme,
    wiki,
    label="links",
    style="dashed",
    color="#2F80ED",
    fontsize="9",
)

# Wiki content components
whitepaper = dot.node(
    "whitepaper",
    "Whitepaper\n(draft)\nPrimary technical documentation",
    shape="box",
    style="filled",
    fillcolor="#D1F2EB",
    penwidth="1.5",
    fontsize="10",
)
faq = dot.node(
    "faq",
    "FAQ\n\nSupplementary Q&A",
    shape="box",
    style="filled",
    fillcolor="#D1F2EB",
    penwidth="1.5",
    fontsize="10",
)
planned = dot.node(
    "planned",
    "Planned Code Examples\n\n\"in the near future\"",
    shape="note",
    style="filled",
    fillcolor="#FEF3C7",
    penwidth="1.5",
    fontsize="10",
)

dot.edge(wiki, whitepaper, style="solid", color="#059669", fontsize="10")
dot.edge(wiki, faq, style="solid", color="#059669", fontsize="10")
dot.edge(wiki, planned, style="dashed", color="#D97706", fontsize="10")

# Reference: Identifi
identifi = dot.node(
    "identifi",
    "Identifi\n(github.com/identifi/identifi)\n\nPublic data protection\n(reference design)",
    shape="box",
    style="filled",
    fillcolor="#F3E8FF",
    penwidth="1.5",
    fontsize="10",
)
dot.edge(
    identifi,
    "repo",
    style="dashed",
    color="#7E22CE",
    fontsize="9",
    label="inspired by",
    dir="back",
)

# Trust model annotation
trust = dot.node(
    "trust",
    "2WAY Focus:\nSecure exchange of\nprivate data among\ntrusted parties",
    shape="folder",
    style="filled",
    fillcolor="#FEE2E2",
    penwidth="1.5",
    fontsize="10",
)
dot.edge(
    "repo",
    trust,
    style="dashed",
    color="#DC2626",
    fontsize="10",
    label="positions as",
)

# Legend cluster at bottom
with dot.subgraph(name="cluster_legend") as c:
    c.attr(style="dashed", color="gray", label="Legend")
    c.node(
        "legend",
        "Repository files: box\nExternal store: cylinder\nPlanned: note\nReferences: dashed edges",
        shape="none",
        fontsize="9",
    )

dot.render("2way_design_architecture", cleanup=False)
print("Diagram generated: 2way_design_architecture.png")