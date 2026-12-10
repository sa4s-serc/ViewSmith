from graphviz import Digraph

dot = Digraph(comment="Earth Defender Architecture", format="png")

dot.attr(rankdir="TB", bgcolor="white")
dot.attr("node", fontname="Helvetica", fontsize="11", style="rounded,filled", margin="0.15,0.08")

# Node styling
CLIENT_STYLE = "style=rounded,filled,color=white,fontname=Helvetica,fontsize=11;"
# Client nodes (JavaScript/WebGL, three.js)
client_nodes = {
    "Client": "fillcolor=#2e86de",
    "game.js (Game Logic)": "fillcolor=#2e86de",
    "gameClient.js (WebSocket/Heartbeat)": "fillcolor=#2e86de",
    "gameDOMHandler.js": "fillcolor=#2e86de",
    "gameElements.js (Three.js)": "fillcolor=#2e86de",
    "main.js": "fillcolor=#2e86de",
}
# Server nodes (Erlang, Cowboy)
server_nodes = {
    "Server (Erlang)": "fillcolor=#2f9e44",
    "Cowboy (HTTP/WebSocket)": "fillcolor=#2f9e44",
    "Jiffy (JSON)": "fillcolor=#2f9e44",
    "local_rooms_state (Master)": "fillcolor=#2f9e44",
    "slave_handler (Slave)": "fillcolor=#2f9e44",
    "monitors (Heartbeat/Election)": "fillcolor=#2f9e44",
    "websocket_handler": "fillcolor=#2f9e44",
    "room (Game Logic)": "fillcolor=#2f9e44",
    "player (Proxy)": "fillcolor=#2f9e44",
}
# Cluster header styling
dot.attr("cluster", fontname="Helvetica-Bold", fontsize="12")

# Client cluster
client_cluster = dot.subcluster("cluster_client")
client_cluster.attr(label="Client Side (JavaScript / Three.js WebGL)")
client_cluster.attr(style="rounded,dashed")
client_cluster.node("Client", "Client", **{**client_nodes["Client"], "shape=box3d"})
client_cluster.node("game.js", "Game Logic + Render Loop", **client_nodes["game.js (Game Logic)"])
client_cluster.node("gameClient.js", "WebSocket Connection / Event Queue / Heartbeat", **client_nodes["gameClient.js (WebSocket/Heartbeat)"])
client_cluster.node("gameDOMHandler.js", "DOM Manipulation (Stats, Room List)", **client_nodes["gameDOMHandler.js"])
client_cluster.node("gameElements.js", "Three.js Entities (Earth, Moon, Sun, Ship, Bullet, Meteorite)", **client_nodes["gameElements.js (Three.js)"])
client_cluster.node("main.js", "Initialization Entry Point", **client_nodes["main.js"])

# Server cluster
server_cluster = dot.subcluster("cluster_server")
server_cluster.attr(label="Server Side (Erlang / Cowboy / Jiffy)")
server_cluster.attr(style="rounded,dashed")
server_cluster.node("Server", "Server", **{**server_nodes["Server (Erlang)"], "shape=box3d"})
server_cluster.node("Cowboy", "Cowboy (HTTP/WebSocket)", **server_nodes["Cowboy (HTTP/WebSocket)"])
server_cluster.node("Jiffy", "Jiffy (JSON Encoding)", **server_nodes["Jiffy (JSON)"])
server_cluster.node("local_rooms_state", "local_rooms_state (Master / Singleton)", **server_nodes["local_rooms_state (Master)"])
server_cluster.node("slave_handler", "slave_handler (Replica)", **server_nodes["slave_handler (Slave)"])
server_cluster.node("monitors", "monitors (Master Election / Failure Detection)", **server_nodes["monitors (Heartbeat/Election)"])
server_cluster.node("websocket_handler", "websocket_handler (WS Protocol)", **server_nodes["websocket_handler"])
server_cluster.node("room", "room (Per-Room Game Logic / Scoring)", **server_nodes["room (Game Logic)"])
server_cluster.node("player", "player (Per-Player Proxy)", **server_nodes["player (Proxy)"])

# Legend / metadata node
legend = dot.node(
    "legend",
    "Legend:\n"
    "  [Client]  JavaScript + Three.js WebGL client\n"
    "  [Server]  Erlang server cluster (master-slave)\n"
    "  Solid arrow = request / command message\n"
    "  Dashed arrow = broadcast / state replication / heartbeat",
    shape="note",
    fillcolor="#f5f5f5",
    style="filled",
    fontsize="10",
)

# Connections
client_cluster.edge("Client", "gameClient.js", style="invis")
client_cluster.edge("gameClient.js", "game.js", style="invis")

# Client -> Server (WebSocket)
client_cluster.edge("gameClient.js", "websocket_handler", label="WebSocket:\nrooms_list, room_add, room_join, action_ship_move, action_ship_shoot, ping, game_reconnect", color="#c0392b", penwidth="1.8")
server_cluster.edge("websocket_handler", "gameClient.js", label="WebSocket replies:\nrooms_list, player_id, room_id, room_players_number, game_life, servers_list", color="#c0392b", penwidth="1.2", style="dashed", dir="back")

# Server internal architecture
server_cluster.edge("local_rooms_state", "websocket_handler", label="registers / routes WS", color="#1e8449", penwidth="1.2")
server_cluster.edge("local_rooms_state", "slave_handler", label="set_state snapshot\n(master -> slave replication)", color="#1e8449", penwidth="1.2", style="dashed")
server_cluster.edge("monitors", "local_rooms_state", label="master election / failure detection", color="#1e8449", penwidth="1.2")
server_cluster.edge("websocket_handler", "room", label="room_add / room_join", color="#1e8449", penwidth="1.2")
server_cluster.edge("room", "player", label="per-player proxy", color="#1e8449", penwidth="1.2")
server_cluster.edge("player", "websocket_handler", label="forward to WS", color="#1e8449", penwidth="1.2")

# Server -> Client (game state broadcasts)
server_cluster.edge("local_rooms_state", "game.js", label="game_master_asteroids_position, game_ship_position, game_reconnect, pong", color="#27ae60", penwidth="1.5", style="dashed")

# Heartbeat reconnection
server_cluster.edge("monitors", "player", label="exponential-backoff reconnect (5 attempts)", color="#8e44ad", penwidth="1", style="dashed")

# Game lifecycle annotations
dot.node("lifecycle", "Room lifecycle:\nCreate room -> Join room -> Leave room -> Cleanup", shape="note", fillcolor="#fef9e7", fontsize="10")

# Metadata / design notes
meta = dot.node(
    "meta",
    "Architecture notes:\n"
    "- Master-slave cluster with central arbitration\n"
    "- Clients connect only to master; servers_list broadcasts available slaves\n"
    "- Observer pattern: local_rooms_state broadcasts players/slaves\n"
    "- AP over CP (CAP)\n"
    "- Thin server / fat client: server arbitrates ship positions; client renders",
    shape="note",
    fillcolor="#eaf2f8",
    fontsize="9",
    margin="0.2,0.1",
)

# Layout hints for readability
dot.attr(subgraph="cluster_client", rank=sink)
dot.attr(subgraph="cluster_server", rank="source")

dot.render("earth_defender_architecture", cleanup=False)