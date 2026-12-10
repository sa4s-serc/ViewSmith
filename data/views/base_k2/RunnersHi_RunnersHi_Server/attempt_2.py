from graphviz import Digraph

dot = Digraph("runnershi_architecture", format="svg")
dot.attr(rankdir="TB", splines="ortho", nodesep=0.6, ranksep=0.8)
dot.attr("node", fontname="Helvetica", fontsize="11", style="rounded,filled")

# ---- Legend ----
dot.node("legend_box", "Components", shape="box", style="rounded", fillcolor="#f0f0f0", fontsize="9")
dot.node("legend_edge", "Communication / Data Flow", shape="edge", style="filled", fillcolor="#4a90d9", fontsize="9")
dot.node("legend_sock", "Socket.IO Real-time Events", shape="ellipse", style="filled", fillcolor="#f5b041", fontsize="9")
dot.node("legend_db", "Persistence", shape="cylinder", style="filled", fillcolor="#c0c0c0", fontsize="9")

# ---- Deployment / Client layer ----
client = dot.node("client", "Mobile / Web Client\n(React / Vue frontend)", shape="box",
                  fillcolor="#7f8c8d", fontcolor="white")
dot.node("rest_api", "REST API\n(HTTPS / Express)",
         shape="cylinder", fillcolor="#3498db", fontcolor="white")
dot.node("socket_api", "Socket.IO /matching\n(Real-time Events)", shape="ellipse",
         fillcolor="#f5b041", fontcolor="black")

# ---- Application core ----
dot.node("app_js", "app.js\n(Express Setup)", shape="box", fillcolor="#2c3e50", fontcolor="white")
dot.node("routes", "Routes\nindex.js", shape="box", fillcolor="#34495e", fontcolor="white")
dot.node("controllers", "Controllers\nauth / matching / ranking / record / user", shape="box",
         fillcolor="#16a085", fontcolor="white")
dot.node("models", "Models\nuser / run / coordinate / game / matching", shape="box",
         fillcolor="#27ae60", fontcolor="white")
dot.node("handlers", "Handlers\nresponseHandler.js / errors.json", shape="box", fillcolor="#8e44ad",
         fontcolor="white")
dot.node("socket_mod", "modules/socket.js\nMatching Engine + Game State", shape="ellipse",
         fillcolor="#f39c12", fontcolor="white")
dot.node("pool", "models/pool.js\npromise-mysql Pool", shape="cylinder", fillcolor="#95a5a6",
         fontcolor="white")

# ---- Database ----
dot.node("mysql", "MySQL\n(runnershi DB)", shape="cylinder", fillcolor="#bdc3c7", fontcolor="#2c3e50")

# ---- Edges: client -> API ----
dot.edge(client, rest_api, label="HTTP requests", color="#95a5a6", penwidth="2")
dot.edge(client, socket_api, label="Socket.IO", color="#e67e22", penwidth="2")

# ---- Edges: API -> core ----
dot.edge(rest_api, app_js, style="dashed", color="#7f8c8d", label="mounts")
dot.edge(app_js, routes, style="dashed", color="#7f8c8d", label="registers")
dot.edge(routes, controllers, color="#2c3e50", label="calls")
dot.edge(controllers, models, color="#2c3e50", label="queries")

# ---- Centralized handlers ----
dot.edge(app_js, handlers, style="dashed", color="#8e44ad", label="formats responses")
dot.edge(handlers, app_js, style="dashed", color="#8e44ad", label="error codes")

# ---- Models -> MySQL (persistence) ----
dot.edge(models, mysql, label="SQL queries", color="#34495e", penwidth="2")
dot.edge(pool, models, style="dotted", color="#95a5a6", label="connection pool")

# ---- Socket.IO engine ----
dot.edge(socket_api, socket_mod, color="#e67e22", penwidth="2", label="events")
dot.edge(socket_mod, controllers, style="dashed", color="#e67e22", label="game logic")
dot.edge(socket_mod, mysql, color="#e67e22", style="dashed", label="persist results")

# ---- JWT auth
dot.edge(client, app_js, style="dotted", color="#c0392b", label="JWT token")

# ---- Layout annotations
dot.node("note_socket", "Socket.IO rooms: live 1v1 matches with\ncountdown, distance win/loss/tie, shared state",
         shape="note", fillcolor="#fdf2e9", fontsize="9")
dot.node("note_badge", "Badge system: 12 achievements\n(wins, pace, distance, streaks)",
         shape="note", fillcolor="#eafaf1", fontsize="9")

dot.edge(socket_mod, note_socket, style="invis")
dot.edge(controllers, note_badge, style="invis")

dot.render()