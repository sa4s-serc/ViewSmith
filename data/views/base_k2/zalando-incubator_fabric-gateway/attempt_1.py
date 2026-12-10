from graphviz import Digraph

graph = Digraph(
    filename="fabric_gateway_architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica", "fontsize": "11"},
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

# --- Styling helpers ---
OPERATOR_COLOR = "#2E5E4E"
CRD_COLOR = "#7B5AA6"
SKIPPER_COLOR = "#B03A2E"
K8S_COLOR = "#0769AD"
DOCS_COLOR = "#E67E22"
BACKEND_COLOR = "#C0392B"
LEGEND_FILL = "#F2F3F4"

def style(name, fill, color, width=None, height=None):
    g.node(
        name,
        fill=True,
        color=color,
        fontcolor="#FFFFFF" if fill != "white" else "#000000",
        fillcolor=fill,
        penwidth=width if width else 1.5,
    )

def label_with_details(name, main, details):
    g.node(name, label=f"{main}\n{details}", shape="box", style="rounded,filled", fillcolor=LEGEND_FILL)

# --- Legend ---
label_with_details("legend", "LEGEND", "Solid arrow = control flow / data flow\nRed edge = reconciliation\nBlue edge = K8s runtime\nGreen fill = operator (Scala/Akka)")


# --- Cluster: Kubernetes Platform ---
with g.subgraph(name="cluster_k8s", label="Kubernetes Cluster", style="rounded", color="#333333", fontcolor="#333333") as k8s:
    # Control plane
    style("fabricgateway_crd", "white", "#1A5276", 1.8, 0.9)
    k8s.node("fabricgateway_crd", "fabricgateways\nCRD (zalando.org/v1)", shape="cylinder", style="rounded,filled", fillcolor="white", color="#1A5276", fontcolor="#1A5276", penwidth=1.8)
    k8s.node("skipper_ingress", "Skipper Ingress\n(extensions/v1beta1)", shape="cylinder", style="rounded,filled", fillcolor="#FDEDEC", color="#B03A2E", fontcolor="#B03A2E", penwidth=1.8)
    k8s.node("stackset", "StackSet\n(weighted backends,\nversioned hosts)", shape="cylinder", style="rounded,filled", fillcolor="#FDEDEC", color="#B03A2E", fontcolor="#B03A2E", penwidth=1.8)
    k8s.node("metacontroller", "Metacontroller CompositeController\n(parent=fgCR, children=ingresses)\nresync ~5s, InPlace update", shape="box3d", style="rounded,filled", fillcolor="#EBF5FB", color="#0E6655", fontcolor="#0E6655", penwidth=1.8)
    k8s.node("backend_svc", "Kubernetes Services /\nStackSet backends", shape="box3d", style="rounded,filled", fillcolor="#FDEDEC", color="#B03A2E", fontcolor="#B03A2E", penwidth=1.8)
    k8s.node("webhook", "Admission webhook\nPOST /validate (Fail policy)", shape="cylinder", style="rounded,filled", fillcolor="#FDEDEC", color="#B03A2E", fontcolor="#B03A2E", penwidth=1.8)

# --- Cluster: Operator ---
with g.subgraph(name="cluster_operator", label="Fabric Gateway Operator (Scala / Akka HTTP)", style="rounded", color=OPERATOR_COLOR, fontcolor=OPERATOR_COLOR) as op:
    op.node("operator", "Fabric Gateway Operator\nAkka HTTP / SynchDomain.scala\nIngressDerivationChain.scala", shape="box3d", style="rounded,filled", fillcolor="#E8F6EF", color=OPERATOR_COLOR, fontcolor=OPERATOR_COLOR, penwidth=2.2)
    op.node("derivation", "Derivation Chain (pure function)\nauth → authz → admin → whitelist →\nrate-limit → CORS → static\n+ StackSet status polling", shape="box", style="rounded,filled", fillcolor="#EAF2F8", color="#5DADE2", penwidth=1.5)

# --- Docs site ---
g.node("docs", "Documentation Site (MkDocs Material)\nSearch (Lunr.js / RxJS) • API + user docs\ndocs-raw/site/ → build → docs/", shape="box", style="rounded,filled", fillcolor="#FDEBD0", color=DOCS_COLOR, fontcolor="#000000", penwidth=1.5)

# --- External users ---
g.node("users", "External Clients", shape="ellipse", style="filled", fillcolor="#D5DBDB", color="#7F8C8D", fontcolor="#000000")


# --- Edges: CRD / operator ---
g.edge("fabricgateway_crd", "operator", label="watch & diff", color="#1A5276", penwidth=1.6, arrowhead="vee")
g.edge("operator", "derivation", label="route tuples", color="#5DADE2", penwidth=1.4, arrowhead="vee")
g.edge("derivation", "skipper_ingress", color="#B03A2E", penwidth=2.0, arrowhead="vee", label="reconcile")
g.edge("fabricgateway_crd", "webhook", color="#1A5276", penwidth=1.2, style="dashed", arrowhead="vee", label="validate")
g.edge("webhook", "skipper_ingress", color="#B03A2E", penwidth=1.0, style="dashed", arrowhead="vee", label="admit")

# --- Edges: metacontroller plumbing ---
g.edge("metacontroller", "skipper_ingress", label="parent-child\n(CR status)", color="#0E6655", penwidth=1.2, arrowhead="vee", style="dotted")
g.edge("skipper_ingress", "backend_svc", color="#C0392B", penwidth=1.6, arrowhead="vee", label="route to")

# --- StackSet / weighted backends ---
g.edge("stackset", "backend_svc", color="#C0392B", penwidth=1.4, arrowhead="vee", label="poll status →\nweighted backends")

# --- TLS termination at gateway ---
g.node("tls", "TLS termination\n443 → 8443\nwebhook CA bundle (base64)", shape="cylinder", style="rounded,filled", fillcolor="#E8DAEF", color="#8E44AD", penwidth=1.2)
g.edge("skipper_ingress", "tls", color="#8E44AD", penwidth=1.0, arrowhead="vee", style="dashed")
g.edge("tls", "users", color="#8E44AD", penwidth=1.0, arrowhead="vee", style="dashed", label="HTTPS")

# --- Users to gateway ---
g.edge("users", "tls", color="#7F8C8D", penwidth=1.2, arrowhead="vee", label="HTTP(S)")

# --- Docs relationship ---
g.edge("docs", "fabricgateway_crd", color="#E67E22", penwidth=1.0, style="dashed", arrowhead="vee", label="generated from\nCRD/schema")

# --- Legend edges ---
g.edge("legend", "legend", color="grey", style="invis")

graph.render(filename="fabric_gateway_architecture", cleanup=True)
graph.render("/tmp/fabric_gateway_architecture", format="png", cleanup=False)
print("Diagram rendered: fabric_gateway_architecture.png")