from graphviz import Digraph


def build_nforge_architecture():
    dot = Digraph(
        comment="nforge_devnote (N4Wiki) - Git-as-Database Distributed Wiki Architecture",
        format="png",
        graph_attr={
            "label": "nforge_devnote (N4Wiki) - Distributed Markdown Wiki using Git-as-Database",
            "labelloc": "t",
            "labeljust": "center",
            "bgcolor": "white",
            "fontname": "Helvetica",
            "fontsize": "12",
        },
        node_attr={
            "shape": "box",
            "style": "rounded,filled",
            "fontname": "Helvetica",
            "fontsize": "10",
        },
        edge_attr={
            "fontname": "Helvetica",
            "fontsize": "9",
        },
    )

    # ---- Layer 1: Client-side (Browser / Frontend) ----
    browser = dot.node(
        "browser",
        "Browser Client\n(jQuery 1.7.2, CodeMirror 2, Jade, localStorage)",
        fillcolor="#dbeafe",
        color="#1d4ed8",
        penwidth="2",
    )
    socket_node = dot.node(
        "socketio",
        "socket.io\n(real-time collaboration)",
        fillcolor="#fef3c7",
        color="#b45309",
        shape="cylinder",
        penwidth="1.5",
    )
    draft_node = dot.node(
        "draft",
        "Draft Persistence\n(localStorage)",
        fillcolor="#dcfce7",
        color="#15803d",
        shape="note",
        penwidth="1.5",
    )

    # ---- Layer 2: Application / API Layer ----
    app_node = dot.node(
        "express",
        "Express 2.x Application\n(app.coffee)",
        fillcolor="#e0f2fe",
        color="#0e7490",
        penwidth="2",
    )
    api_node = dot.node(
        "api",
        "REST API\n/api/{wiki}/pages/{name}",
        fillcolor="#fef9c3",
        color="#b45309",
        shape="ellipse",
        penwidth="1.5",
    )
    backbones = [
        ("userApp", "Backbone: userApp.coffee"),
        ("wikiApp", "Backbone: wikiApp.coffee"),
        ("fileApp", "Backbone: fileApp.coffee"),
        ("adminApp", "Backbone: adminApp.coffee"),
    ]
    for name, label in backbones:
        dot.node(name, label, fillcolor="#f3e8ff", color="#7e22ce", penwidth=1)

    # ---- Layer 3: Domain Layer ----
    wiki_node = dot.node(
        "wiki",
        "Domain: lib/wiki.js\n(Page CRUD, History, Search, Rollback)",
        fillcolor="#e6fffa",
        color="#0c4a6e",
        penwidth="2",
    )
    graph_node = dot.node(
        "graph",
        "History Engine\nlib/graph.js\n(commit/tree walk)",
        fillcolor="#e6fffa",
        color="#0c4a6e",
        penwidth="1.5",
    )
    users_node = dot.node(
        "users",
        "Authentication\nlib/users.js\n(SHA-512 HMAC salted hashing)",
        fillcolor="#fbeaea",
        color="#b91c1c",
        penwidth="1.5",
    )
    renderer_node = dot.node(
        "renderer",
        "Rendering\nlib/renderer.js\n(Markdown -> HTML)",
        fillcolor="#e6fffa",
        color="#0c4a6e",
        penwidth="1.5",
    )

    # ---- Layer 4: Storage Layer (Git-as-Database) ----
    gitfs_node = dot.node(
        "gitfs",
        "Storage: lib/gitfs.js\n(Git VFS - vendored node-git)",
        fillcolor="#fde68a",
        color="#b45309",
        penwidth="2",
    )
    delta_node = dot.node(
        "delta",
        "Delta Decoder\nlib/delta.js\n(memoization & eviction)",
        fillcolor="#fde68a",
        color="#b45309",
        penwidth="1.5",
    )
    git_node = dot.node(
        "git",
        "Git Repository\n(packfiles - read only)",
        fillcolor="#fef9c3",
        color="#a16207",
        shape="cylinder",
        penwidth="1.5",
    )

    # ---- Side concerns ----
    email_node = dot.node(
        "email",
        "Email Notifications\n(nodemailer)",
        fillcolor="#f0f9ff",
        color="#1d4ed8",
        shape="note",
        penwidth="1",
    )

    # ---- Edges: Browser <-> Server ----
    dot.edge(browser, express, label="HTTP / WebSocket", color="#1d4ed8")
    dot.edge(browser, draft, label="reads/writes", style="dashed", color="#15803d")
    dot.edge(browser, socketio, label="dup detection (500ms debounce)", color="#b45309")

    # ---- Edges: Express -> Domain ----
    dot.edge(express, wiki, label="orchestrates", color="#0c4a6e")
    dot.edge(express, users, label="auth", color="#b91c1c")
    dot.edge(wiki, graph, label="history queries", color="#0c4a6e")
    dot.edge(wiki, renderer, label="render markdown", color="#0c4a6e")
    dot.edge(wiki, email, label="page-change email", style="dashed", color="#1d4ed8")

    # ---- Edges: Domain -> Storage ----
    dot.edge(wiki, gitfs, label="facade over Git", color="#b45309")
    dot.edge(graph, gitfs, label="commit/tree ops", color="#b45309")
    dot.edge(gitfs, delta, label="delta decompression", color="#b45309")
    dot.edge(gitfs, git, label="reads packfiles", color="#a16207")
    dot.edge(git, gitfs, label="object lookup", style="dashed", color="#a16207")

    # ---- Backbone modules monitored by app ----
    for b in backbones:
        dot.edge(app_node, b, label="loads", style="dashed", color="#7e22ce")

    return dot


if __name__ == "__main__":
    build_nforge_architecture().render("nforge_devnote_architecture")