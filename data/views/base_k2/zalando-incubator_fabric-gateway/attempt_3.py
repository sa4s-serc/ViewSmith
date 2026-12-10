from graphviz import Digraph

graph = Digraph(
    filename="fabric_gateway_architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white", "splines": "true"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica", "fontsize": "11"},
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

OPERATOR_COLOR = "#2E5E4E"
CRD_COLOR = "#1A5276"
SKIPPER_COLOR = "#B03A2E"
K8S_COLOR = "#0769AD"
WEBHOOK_COLOR = "#8E44AD"
TLS_COLOR = "#8E44AD"
DOCS_COLOR = "#B9770E"
LEGEND_FILL = "#F2F3F4"

def style(name, label, fill, color, width=1.5):
    graph.node(
        name,
        label=label,
        shape="box",
        style="rounded,filled",
        fillcolor=fill,
        color=color,
        fontcolor="#FFFFFF" if fill != "white" else "#000000",
        penwidth=width,
    )

# Legend
graph.node("legend", label="LEGEND\nSolid arrow = control flow / data flow\nRed edge = reconciliation\nBlue edge = K8s runtime\nGreen fill = operator (Scala/Akka)", shape="box", style="filled", fillcolor=LEGEND_FILL, color="grey", fontcolor="black", fontsize="10")

# Kubernetes Cluster subgraph
with graph.subgraph(name="cluster_k8s", label="Kubernetes Cluster", style="rounded", color="#333333", fontname="Helvetica", fontsize="12") as k8s:
    style("fabricgateway_crd", "fabricgateways CR\n(zalando.org/v1)", "white", CRD_COLOR, 1.8)
    style("skipper_ingress", "Skipper Ingress\n(extensions/v1beta1)", "#FDEDEC", SKIPPER_COLOR, 1.8)
    style("stackset", "StackSet\n(weighted backends,\nversioned hosts)", "#FDEDEC", SKIPPER_COLOR, 1.8)
    style("metacontroller", "Metacontroller CompositeController\nparent=fgCR, children=ingresses\nresync ~5s, InPlace update", "#EBF5FB", "#0E6655", 1.8)
    style("backend_svc", "Kubernetes Services /\nStackSet backends", "#FDEDEC", SKIPPER_COLOR, 1.8)
    style("webhook", "Admission webhook\nPOST /validate (Fail policy)", "#FDEDEC", WEBHOOK_COLOR, 1.8)

# Operator subgraph
with graph.subgraph(name="cluster_operator", label="Fabric Gateway Operator (Scala / Akka HTTP)", style="rounded", color=OPERATOR_COLOR, fontname="Helvetica", fontsize="12") as op:
    style("operator", "Fabric Gateway Operator\nAkka HTTP / SynchDomain.scala\nIngressDerivationChain.scala", "#E8F6EF", OPERATOR_COLOR, 2.2)
    style("derivation", "Derivation Chain (pure function)\nauth → authz → admin → whitelist →\nrate-limit → CORS → static\n+ StackSet status polling", "#EAF2F8", "#5DADE2", 1.5)

# External docs site
graph.node("docs", label="Documentation Site (MkDocs Material)\nSearch (Lunr.js / RxJS) • API + user docs\ndocs-raw/site/ → build → docs/", shape="box", style="rounded,filled", fillcolor="#FDEBD0", color=DOCS_COLOR, fontcolor="#000000", penwidth=1.5)

# External clients
graph.node("users", label="External Clients", shape="ellipse", style="filled", fillcolor="#D5DBDB", color="#7F8C8D", fontcolor="#000000")

# TLS termination
graph.node("tls", label="TLS termination\n443 → 8443\nwebhook CA bundle (base64)", shape="cylinder", style="rounded,filled", fillcolor="#E8DAEF", color=TLS_COLOR, fontcolor="#FFFFFF", penwidth=1.2)

# Edges: CRD -> operator
graph.edge("fabricgateway_crd", "operator", label="watch & diff", color=CRD_COLOR, penwidth=1.6, arrowhead="vee")

# Edges: operator -> derivation
graph.edge("operator", "derivation", label="route tuples", color="#5DADE2", penwidth=1.4, arrowhead="vee")

# Edges: derivation -> skipper ingress (reconciliation)
graph.edge("derivation", "skipper_ingress", label="reconcile", color=SKIPPER_COLOR, penwidth=2.0, arrowhead="vee")

# Edges: CRD -> webhook (validation)
graph.edge("fabricgateway_crd", "webhook", label="validate", color=CRD_COLOR, penwidth=1.2, style="dashed", arrowhead="vee")

# Edges: webhook -> skipper ingress
graph.edge("webhook", "skipper_ingress", label="admit", color=WEBHOOK_COLOR, penwidth=1.0, style="dashed", arrowhead="vee")

# Edges: metacontroller -> skipper ingress
graph.edge("metacontroller", "skipper_ingress", label="parent-child (CR status)", color="#0E6655", penwidth=1.2, arrowhead="vee", style="dotted")

# Edges: skipper ingress -> backend services
graph.edge("skipper_ingress", "backend_svc", label="route to", color=SKIPPER_COLOR, penwidth=1.6, arrowhead="vee")

# Edges: stackset -> backend services
graph.edge("stackset", "backend_svc", label="poll status → weighted backends", color=SKIPPER_COLOR, penwidth=1.4, arrowhead="vee")

# Edges: TLS termination
graph.edge("skipper_ingress", "tls", color=TLS_COLOR, penwidth=1.0, arrowhead="vee", style="dashed")
graph.edge("tls", "users", color=TLS_COLOR, penwidth=1.0, arrowhead="vee", style="dashed", label="HTTPS")
graph.edge("users", "tls", color="#7F8C8D", penwidth=1.2, arrowhead="vee", label="HTTP(S)")

# Edge: docs generated from CRD
graph.edge("docs", "fabricgateway_crd", label="generated from\nCRD/schema", color=DOCS_COLOR, penwidth=1.0, style="dashed", arrowhead="vee")

# Invisible edge to keep legend positioned
graph.edge("legend", "legend", color="grey", style="invis")

graph.render(filename="fabric_gateway_architecture", cleanup=True)
print("Diagram rendered: fabric_gateway_architecture.png")