from graphviz import Digraph

graph = Digraph(
    filename="fabric_gateway_architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white"},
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

def style(name, fill, color, width=None, height=None):
    graph.node(
        name,
        fill=True,
        color=color,
        fontcolor="#FFFFFF" if fill != "white" else "#000000",
        fillcolor=fill,
        penwidth=width if width else 1.5,
    )

def label_with_details(name, main, details):
    graph.node(name, label=f"{main}\n{details}", shape="box", style="rounded,filled", fillcolor=LEGEND_FILL)

label_with_details("legend", "LEGEND", "Solid arrow = control flow / data flow\nRed edge = reconciliation\nBlue edge = K8s runtime\nGreen fill = operator (Scala/Akka)")

with graph.subgraph(name="cluster_k8s", label="Kubernetes Cluster", style="rounded", color="#333333", fontcolor="#333333") as k8s:
    k8s.node("fabricgateway_crd", "fabricgateways\nCRD (zalando.org/v1)", shape="cylinder", style="rounded,filled", fillcolor="white", color=CRD_COLOR, fontcolor=CRD_COLOR, penwidth=1.8)
    k8s.node("skipper_ingress", "Skipper Ingress\n(extensions/v1beta1)", shape="cylinder", style="rounded,filled", fillcolor="#FDEDEC", color=SKIPPER_COLOR, fontcolor=SKIPPER_COLOR, penwidth=1.8)
    k8s.node("stackset", "StackSet\n(weighted backends,\nversioned hosts)", shape="cylinder", style="rounded,filled", fillcolor="#FDEDEC", color=SKIPPER_COLOR, fontcolor=SKIPPER_COLOR, penwidth=1.8)
    k8s.node("metacontroller", "Metacontroller CompositeController\n(parent=fgCR, children=ingresses)\nresync ~5s, InPlace update", shape="box3d", style="rounded,filled", fillcolor="#EBF5FB", color="#0E6655", fontcolor="#0E6655", penwidth=1.8)
    k8s.node("backend_svc", "Kubernetes Services /\nStackSet backends", shape="box3d", style="rounded,filled", fillcolor="#FDEDEC", color=SKIPPER_COLOR, fontcolor=SKIPPER_COLOR, penwidth=1.8)
    k8s.node("webhook", "Admission webhook\nPOST /validate (Fail policy)", shape="cylinder", style="rounded,filled", fillcolor="#FDEDEC", color=WEBHOOK_COLOR, fontcolor=WEBHOOK_COLOR, penwidth=1.8)

with graph.subgraph(name="cluster_operator", label="Fabric Gateway Operator (Scala / Akka HTTP)", style="rounded", color=OPERATOR_COLOR, fontcolor=OPERATOR_COLOR) as op:
    op.node("operator", "Fabric Gateway Operator\nAkka HTTP / SynchDomain.scala\nIngressDerivationChain.scala", shape="box3d", style="rounded,filled", fillcolor="#E8F6EF", color=OPERATOR_COLOR, fontcolor=OPERATOR_COLOR, penwidth=2.2)
    op.node("derivation", "Derivation Chain (pure function)\nauth → authz → admin → whitelist →\nrate-limit → CORS → static\n+ StackSet status polling", shape="box", style="rounded,filled", fillcolor="#EAF2F8", color="#5DADE2", penwidth=1.5)

graph.node("docs", "Documentation Site (MkDocs Material)\nSearch (Lunr.js / RxJS) • API + user docs\ndocs-raw/site/ → build → docs/", shape="box", style="rounded,filled", fillcolor="#FDEBD0", color=DOCS_COLOR, fontcolor="#000000", penwidth=1.5)

graph.node("users", "External Clients", shape="ellipse", style="filled", fillcolor="#D5DBDB", color="#7F8C8D", fontcolor="#000000")

graph.node("tls", "TLS termination\n443 → 8443\nwebhook CA bundle (base64)", shape="cylinder", style="rounded,filled", fillcolor="#E8DAEF", color=TLS_COLOR, fontcolor="#FFFFFF", penwidth=1.2)

graph.edge("fabricgateway_crd", "operator", label="watch & diff", color=CRD_COLOR, penwidth=1.6, arrowhead="vee")
graph.edge("operator", "derivation", label="route tuples", color="#5DADE2", penwidth=1.4, arrowhead="vee")
graph.edge("derivation", "skipper_ingress", color=SKIPPER_COLOR, penwidth=2.0, arrowhead="vee", label="reconcile")
graph.edge("fabricgateway_crd", "webhook", color=CRD_COLOR, penwidth=1.2, style="dashed", arrowhead="vee", label="validate")
graph.edge("webhook", "skipper_ingress", color=WEBHOOK_COLOR, penwidth=1.0, style="dashed", arrowhead="vee", label="admit")

graph.edge("metacontroller", "skipper_ingress", label="parent-child\n(CR status)", color="#0E6655", penwidth=1.2, arrowhead="vee", style="dotted")
graph.edge("skipper_ingress", "backend_svc", color=SKIPPER_COLOR, penwidth=1.6, arrowhead="vee", label="route to")
graph.edge("stackset", "backend_svc", color=SKIPPER_COLOR, penwidth=1.4, arrowhead="vee", label="poll status →\nweighted backends")

graph.edge("skipper_ingress", "tls", color=TLS_COLOR, penwidth=1.0, arrowhead="vee", style="dashed")
graph.edge("tls", "users", color=TLS_COLOR, penwidth=1.0, arrowhead="vee", style="dashed", label="HTTPS")
graph.edge("users", "tls", color="#7F8C8D", penwidth=1.2, arrowhead="vee", label="HTTP(S)")

graph.edge("docs", "fabricgateway_crd", color=DOCS_COLOR, penwidth=1.0, style="dashed", arrowhead="vee", label="generated from\nCRD/schema")

graph.edge("legend", "legend", color="grey", style="invis")

graph.render(filename="fabric_gateway_architecture", cleanup=True)
print("Diagram rendered: fabric_gateway_architecture.png")