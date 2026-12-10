from graphviz import Digraph


def build_diagram():
    dot = Digraph(
        filename="codis_architecture",
        engine="dot",
        format="png",
        graph_attr={
            "label": "CodisLabs Codis — Merged Architecture View\n(Client-Server Style, High-Level, Maintainability Focus)",
            "labelloc": "t",
            "fontsize": "14",
            "rankdir": "TB",
            "bgcolor": "white",
            "nodesep": "0.45",
            "ranksep": "0.7",
        },
        node_attr={
            "shape": "box",
            "style": "rounded,filled",
            "fontname": "Helvetica",
            "fontsize": "11",
            "margin": "0.18,0.12",
        },
        edge_attr={
            "fontname": "Helvetica",
            "fontsize": "10",
        },
    )

    # ---- Legend / scope node ----
    scope = dot.node(
        "scope",
        "Entire System\nMaintainability Focus: scalability, fault tolerance, security",
        shape="box",
        style="rounded,filled,dashed",
        fillcolor="#f4f6f7",
        color="#4a5568",
        penwidth="1.2",
        fontsize="10",
    )

    # ---- External actors ----
    user = dot.node(
        "user",
        "Client\n(HTTP/Admin UI)",
        shape="box",
        style="rounded,filled",
        fillcolor="#dbeafe",
        color="#1e40af",
        penwidth="1.5",
    )
    prometheus = dot.node(
        "prometheus",
        "Metrics\n(Prometheus)",
        shape="box",
        style="rounded,filled",
        fillcolor="#dcfce7",
        color="#15803d",
        penwidth="1.5",
    )
    etcd = dot.node(
        "etcd",
        "Etcd\n(Service Discovery)",
        shape="box",
        style="rounded,filled",
        fillcolor="#fee2e2",
        color="#b91c1c",
        penwidth="1.5",
    )
    mysql = dot.node(
        "mysql",
        "MySQL\n(Storage Engine)",
        shape="box",
        style="rounded,filled",
        fillcolor="#fef3c7",
        color="#b45309",
        penwidth="1.5",
    )

    # ---- Internal components (high level, maintainability annotated) ----
    proxy = dot.node(
        "proxy",
        "Codis Proxy\n\n[admin auth]\n[fault tolerance: failover]",
        shape="box",
        style="rounded,filled",
        fillcolor="#e0f2fe",
        color="#0369a1",
        penwidth="1.5",
    )
    manager = dot.node(
        "manager",
        "Manager\n\n[config management]\n[maintainability]",
        shape="box",
        style="rounded,filled",
        fillcolor="#ede9fe",
        color="#6d28d9",
        penwidth="1.5",
    )
    routes = dot.node(
        "routes",
        "Routes\n\n[read/write\nrouting]",
        shape="box",
        style="rounded,filled",
        fillcolor="#fef9c3",
        color="#a16207",
        penwidth="1.5",
    )
    data_senders = dot.node(
        "data_senders",
        "DataSenders\n\n[write data]\n[load balancing]",
        shape="box",
        style="rounded,filled",
        fillcolor="#e0e7ff",
        color="#3730a3",
        penwidth="1.5",
    )
    data_processors = dot.node(
        "data_processors",
        "DataProcessors\n\n[read data]\n[caching]",
        shape="box",
        style="rounded,filled",
        fillcolor="#fce7f3",
        color="#be185d",
        penwidth="1.5",
    )
    region = dot.node(
        "region",
        "Cluster Region\n\n[replication]\n[scalability]",
        shape="box",
        style="rounded,filled,dashed",
        fillcolor="#f1f5f9",
        color="#4a5568",
        penwidth="1.2",
    )

    # ---- Edges: static behavior, unidirectional arrows ----
    dot.edge(user, proxy, label="1. admin/API", color="#1e40af", fontsize="10")
    dot.edge(user, manager, label="2. API", color="#1e40af", fontsize="10")
    dot.edge(proxy, routes, label="3. proxy routes", color="#0369a1", fontsize="10")
    dot.edge(proxy, data_senders, label="4. write", color="#0369a1", fontsize="10")
    dot.edge(manager, routes, label="5. config", color="#6d28d9", fontsize="10")
    dot.edge(routes, data_senders, label="6. dispatch", color="#a16207", fontsize="10")
    dot.edge(routes, data_processors, label="7. dispatch", color="#a16207", fontsize="10")
    dot.edge(data_senders, mysql, label="8. write", color="#b45309", fontsize="10")
    dot.edge(data_processors, mysql, label="9. read", color="#b45309", fontsize="10")
    dot.edge(mysql, etcd, label="10. discovery", color="#b91c1c", fontsize="10")
    dot.edge(etcd, proxy, label="11. cluster view", color="#b91c1c", fontsize="10")
    dot.edge(prometheus, proxy, label="12. metrics", color="#15803d", style="dashed", fontsize="10")
    dot.edge(prometheus, manager, label="13. metrics", color="#15803d", style="dashed", fontsize="10")

    # ---- Maintainability scope linkage ----
    dot.edge(scope, region, label="", style="invis")
    dot.edge(region, mysql, label="", style="invis")
    dot.edge(scope, proxy, label="", style="invis")
    dot.edge(scope, manager, label="", style="invis")
    dot.edge(scope, routes, label="", style="invis")
    dot.edge(scope, data_senders, label="", style="invis")
    dot.edge(scope, data_processors, label="", style="invis")

    return dot


if __name__ == "__main__":
    d = build_diagram()
    d.render(cleanup=False)