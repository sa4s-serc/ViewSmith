from graphviz import Digraph

dot = Digraph(comment="Earth Defender Architecture", format="png")

dot.attr(rankdir="TB", bgcolor="white")
dot.attr("node", fontname="Helvetica", fontsize="11", style="rounded,filled", margin="0.15,0.08")

CLIENT_STYLE = "style=rounded,filled,color=white,fontname=Helvetica,fontsize=11;"
SERVER_STYLE = "style=rounded,filled,color=white,fontname=Helvetica,fontsize=11;"
SUB_STYLE = "style=rounded,filled,color=white,fontname=Helvetica,fontsize=11;"
LEGEND_STYLE = "style=filled,rounded"

client_nodes = {
    "Client": CLIENT_STYLE + "fillcolor=#2e86de;shape=box3d;",
    "game.js": CLIENT_STYLE + "fillcolor=#2e86de;",
    "gameClient.js": CLIENT_STYLE + "fillcolor=#2e86de;",
    "gameDOMHandler.js": CLIENT_STYLE + "fillcolor=#2e86de;",
    "gameElements.js": CLIENT_STYLE + "fillcolor=#2e86de;",
    "main.js": CLIENT_STYLE + "fillcolor=#2e86de;",
}
server_nodes = {
    "Server": SERVER_STYLE + "fillcolor=#2f9e44;shape=box3d;",
    "Cowboy": SERVER_STYLE + "fillcolor=#2f9e44;",
    "Jiffy": SERVER_STYLE + "fillcolor=#2f9e44;",
    "local_rooms_state": SERVER_STYLE + "fillcolor=#2f9e44;",
    "slave_handler": SERVER_STYLE + "fillcolor=#2f9e44;",
    "monitors": SERVER_STYLE + "fillcolor=#2f9e44;",
    "websocket_handler": SERVER_STYLE + "fillcolor=#2f9e44;",
    "room": SERVER_STYLE + "fillcolor=#2f9e44;",
    "player": SERVER_STYLE + "fillcolor=#2f9e44;",
}
cluster_style = "style=rounded,dashed;"
dot.attr("cluster", fontname="Helvetica-Bold", fontsize="12")

client_cluster = dot.subcluster("cluster_client")
client_cluster.attr(label="Client Side (JavaScript / Three.js WebGL)")
client_cluster.attr(cluster_style)
client_cluster.node("Client", "Client", **{"shape": "box3d", "fillcolor": "#2e86de"})
client_cluster.node("game.js", "Game Logic + Render Loop", **client_nodes["game.js"])
client_cluster.node("gameClient.js", "WebSocket Connection / Event Queue / Heartbeat", **client_nodes["gameClient.js"])
client_cluster.node("gameDOMHandler.js", "DOM Manipulation (Stats, Room List)", **client_nodes["gameDOMHandler.js"])
client_cluster.node("gameElements.js", "Three.js Entities (Earth, Moon, Sun, Ship, Bullet, Meteorite)", **client_nodes["gameElements.js"])
client_cluster.node("main.js", "Initialization Entry Point", **client_nodes["main.js"])

server_cluster = dot.subcluster("cluster_server")
server_cluster.attr(label="Server Side (Erlang / Cowboy / Jiffy)")
server_cluster.attr(cluster_style)
server_cluster.node("Server", "Server", **{"shape": "box3d", "fillcolor": "#2f9e44"})
server_cluster.node("Cowboy", "Cowboy (HTTP/WebSocket)", **server_nodes["Cowboy"])
server_cluster.node("Jiffy", "Jiffy (JSON Encoding)", **server_nodes["Jiffy"])
server_cluster.node("local_rooms_state", "local_rooms_state (Master / Singleton)", **server_nodes["local_rooms_state"])
server_cluster.node("slave_handler", "slave_handler (Replica)", **server_nodes["slave_handler"])
server_cluster.node("monitors", "monitors (Master Election / Failure Detection)", **server_nodes["monitors"])
server_cluster.node("websocket_handler", "websocket_handler (WS Protocol)", **server_nodes["websocket_handler"])
server_cluster.node("room", "room (Per-Room Game Logic / Scoring)", **server_nodes["room"])
server_cluster.node("player", "player (Per-Player Proxy)", **server_nodes["player"])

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

# Client-internal wiring
client_cluster.edge("Client", "game.js", style="invis")
client_cluster.edge("game.js", "gameElements.js", style="invis")
client_cluster.edge("gameElements.js", "gameClient.js", style="invis")
client_cluster.edge("gameClient.js", "gameDOMHandler.js", style="invis")
client_cluster.edge("main.js", "Client", style="invis")

# Client -> Server (WebSocket)
client_cluster.edge(
    "gameClient.js", "websocket_handler",
    label="WebSocket:\nrooms_list, room_add, room_join, action_ship_move, action_ship_shoot, game_ship_position, ping, game_reconnect",
    color="#c0392b", penwidth="1.8",
)
server_cluster.edge(
    "websocket_handler", "gameClient.js",
    label="WebSocket replies:\nrooms_list, player_id, room_id, room_players_number, game_life, asteroid_position_set, ship_position_set, ship_shoot, servers_list, servers_list_redirect, remove_ship_scene, pong",
    color="#c0392b", penwidth="1.2", style="dashed",
)

# Server internal architecture
server_cluster.edge("local_rooms_state", "websocket_handler", label="registers / routes WS", color="#1e8449", penwidth="1.2")
server_cluster.edge("local_rooms_state", "slave_handler", label="set_state snapshot (master -> slave replication)", color="#1e8449", penwidth="1.2", style="dashed")
server_cluster.edge("monitors", "local_rooms_state", label="master election / failure detection", color="#1e8449", penwidth="1.2")
server_cluster.edge("websocket_handler", "room", label="room_add / room_join", color="#1e8449", penwidth="1.2")
server_cluster.edge("room", "player", label="per-player proxy", color="#1e8449", penwidth="1.2")
server_cluster.edge("player", "websocket_handler", label="forward to WS", color="#1e8449", penwidth="1.2")
server_cluster.edge("Cowboy", "websocket_handler", label="HTTP/WebSocket transport", color="#1e8449", penwidth="1.2")
server_cluster.edge("Jiffy", "websocket_handler", label="JSON encode/decode", color="#1e8449", penwidth="1.2")

# Server -> Client (game state broadcasts)
server_cluster.edge("local_rooms_state", "game.js", label="game_master_asteroids_position, ship_position_set, game_reconnect, pong", color="#27ae60", penwidth="1.5", style="dashed")

# Heartbeat reconnection
server_cluster.edge("monitors", "player", label="exponential-backoff reconnect (5 attempts)", color="#8e44ad", penwidth="1", style="dashed")

# Annotations
dot.node("lifecycle", "Room lifecycle:\nCreate room -> Join room -> Leave room -> Cleanup", shape="note", fillcolor="#fef9e7", fontsize="10")
dot.node(
    "meta",
    "Architecture notes:\n"
    "- Master-slave cluster with central arbitration\n"
    "- Clients connect only to master; servers_list broadcasts available slaves\n"
    "- Observer pattern: local_rooms_state broadcasts players/slaves\n"
    "- Proxy pattern: player proxies room messages to client WebSocket\n"
    "- AP over CP (CAP)\n"
    "- Thin server / fat client: server arbitrates ship positions; client renders",
    shape="note",
    fillcolor="#eaf2f8",
    fontsize="9",
    margin="0.2,0.1",
)

dot.render("earth_defender_architecture", cleanup=False)