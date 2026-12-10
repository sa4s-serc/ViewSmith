import os

import graphviz

try:
    from graphviz import Digraph
except Exception:
    import graphviz as Digraph

def main():
    dot = Digraph("arclytics_simcct", format="png")
    dot.attr(rankdir="LR", graph_attr={"splines": "true", "nodesep": 0.6, "ranksep": 1.2})
    dot.attr("node", shape="box", style="rounded,filled", fontname="Helvetica")

    def n(name, label, fill, shape="box"):
        dot.node(name, label, fillcolor=fill, shape=shape)

    # --- External ---
    n("browser", "Arclytics Web Client (React SPA)", "#dbeafe", "ellipse")
    n("internet", "Internet / Users", "#e5e7eb")

    # --- API tier ---
    n("ingress", "GKE Ingress / NGINX\nHTTPS termination", "#fecaca")
    n("simcct", "SimCCT API Service\nFlask-RESTful /v1/sim\nAuth, Alloy CRUD,\nSimulation runs", "#dbeafe")
    n("arclytics", "Arclytics API Service\nFlask /v1/arc\nAnalytics, t-SNE, Caching", "#dbeafe")
    n("swagger", "Swagger UI Service\nOpenAPI docs", "#e0f2fe")

    # --- Background processing ---
    n("celery", "Celery Worker\nRedis broker + Dask\nAsync simulation tasks", "#fef9c3")
    n("dask", "Dask Distributed\nParallel simulation compute", "#fef9c3")

    # --- Data / storage ---
    n("mongo", "MongoDB\nReplica Set (3-node, SSD)\nUsers, Alloys, Simulations", "#dcfce7")
    n("redis", "Redis\nBroker /1, Result /2,\nCaching, Sessions", "#dcfce7")
    n("fluentd", "Fluentd\nLogging daemon", "#ede9fe")
    n("es", "Elasticsearch 7.3.2\n(2-node)", "#fee2e2")
    n("apm", "APM Server\n(observability)", "#fee2e2")
    n("kibana", "Kibana\nLog query UI", "#fee2e2")

    # --- DevOps / platform ---
    n("gke", "GKE Cluster (australia-southeast1-a)\nSkaffold / docker-compose-gke.yaml", "#e0e7ff")
    n("secrets", "K8s Secrets (efk-secrets, API keys)", "#fce7f3")

    # --- Edges ---
    def e(a, b, label, style="solid", color="#374151", penwidth=1.4):
        dot.edge(a, b, label=label, style=style, color=color, penwidth=penwidth)

    # Client -> API
    e("browser", "internet", "HTTPS", color="#2563eb")
    e("browser", "ingress", "HTTPS + JWT cookie / sid", color="#2563eb")
    e("ingress", "simcct", "REST /v1/sim", color="#2563eb")
    e("ingress", "arclytics", "REST /v1/arc", color="#2563eb")
    e("ingress", "swagger", "Docs UI", color="#2563eb")

    # SimCCT internals
    e("simcct", "celery", "POST /v1/sim/ (async dispatch)", color="#b45309")
    e("celery", "dask", "Dask tasks", color="#b45309")
    e("celery", "mongo", "Log in users (celery_beat)", style="dashed", color="#6b7280")
    e("dask", "mongo", "Simulation results", color="#b45309")

    # Data access
    e("simcct", "mongo", "MongoEngine ODM", color="#15803d")
    e("arclytics", "mongo", "MongoDB wrappers (pandas)", color="#15803d")
    e("simcct", "redis", "Broker /1  Sessions", style="dashed", color="#166534")
    e("arclytics", "redis", "Cache 120s / Sessions", style="dashed", color="#166534")
    e("celery", "redis", "Result /2", style="dashed", color="#166534")

    # EFK logging
    e("simcct", "fluentd", "Fluentd logs", style="dotted", color="#9ca3af")
    e("arclytics", "fluentd", "Fluentd logs", style="dotted", color="#9ca3af")
    e("celery", "fluentd", "Fluentd logs", style="dotted", color="#9ca3af")
    e("fluentd", "es", "TLS", style="dotted", color="#9ca3af")
    e("apm", "es", "metrics", style="dotted", color="#9ca3af")
    e("kibana", "es", "Query UI", style="solid", color="#9ca3af")

    # Platform / deployment
    e("gke", "ingress", "hosts", style="dotted", color="#4c1d95")
    e("gke", "simcct", "hosts", style="dotted", color="#4c1d95")
    e("gke", "arclytics", "hosts", style="dotted", color="#4c1d95")
    e("gke", "celery", "hosts", style="dotted", color="#4c1d95")
    e("gke", "mongo", "StatefulSet (SSD)", style="dotted", color="#4c1d95")
    e("gke", "redis", "StatefulSet", style="dotted", color="#4c1d95")
    e("gke", "fluentd", "DaemonSet", style="dotted", color="#4c1d95")
    e("gke", "es", "StatefulSet", style="dotted", color="#4c1d95")
    e("secrets", "gke", "env injection", style="dotted", color="#be123c")

    # Auth / admin flow annotation
    dot.node("note", "Auth: cookie sessions (Redis) + JWT tokens | Admin promotion: multi-step token flow", shape="note", fillcolor="#fafaf9", fontsize="10")
    dot.edge("simcct", "note", style="invis", arrowhead="none")

    out = "/tmp/arclytics_simcct_architecture"
    dot.render(out, cleanup=True)
    print("Wrote", os.path.join(out, "arclytics_simcct_architecture.png"))

if __name__ == "__main__":
    main()