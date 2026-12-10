from diagrams import Graph, Cluster, Entity, Edge
from diagrams.onprem import client as Client
from diagrams.onprem import database as Database
from diagrams.onprem import server as Server
from diagrams.programming import elixir as Elixir
from diagrams.programming import javascript as Javascript

# Define the graph style
graph = Graph("Earth Defender Architecture", direction=Graph.TOP_DOWN, ratio="compress")

# Define clusters for logical grouping
with Cluster("Client Side (JavaScript/Three.js)"):
    game_js = Entity("game.js", "Core Engine")
    game_client_js = Entity("gameClient.js", "Network Manager")
    game_elements_js = Entity("gameElements.js", "Scene Graph")
    game_dom_js = Entity("gameDOMHandler.js", "UI & Input")
    index_html = Entity("index.html", "Entry Point")
    style_css = Entity("style.css", "Styling")

with Cluster("Network Layer"):
    websocket = Entity("WebSocket", "Full-Duplex Communication")
    heartbeat = Entity("Heartbeat", "Ping/Pong")
    reconnection = Entity("Exponential Backoff", "Reconnection Logic")

with Cluster("Server Side (Erlang/OTP)"):
    earth_defender_app = Entity("earth_defender_app.erl", "Application Entry")
    earth_defender_sup = Entity("earth_defender_sup.erl", "Supervisor")
    websocket_handler = Entity("websocket_handler.erl", "Gateway")
    local_rooms_state = Entity("local_rooms_state.erl", "Global Registry")
    room = Entity("room.erl", "Game Session (Master)")
    player = Entity("player.erl", "Messenger")
    slave_handler = Entity("slave_handler.erl", "Replica Logic")
    monitors = Entity("monitors.erl", "Health Check")
    utils = Entity("utils.erl", "Utilities")

with Cluster("Distributed System Topology"):
    master_node = Entity("Master Node", "Authoritative Arbiter")
    slave_node_1 = Entity("Slave Node 1", "Replica")
    slave_node_2 = Entity("Slave Node 2", "Replica")
    election = Entity("Bully Algorithm", "Failover Election")

# Client Internal Connections
index_html >> game_js
index_html >> game_dom_js
game_js >> game_elements_js
game_dom_js >> game_elements_js
game_client_js >> websocket
game_client_js >> reconnection

# Client to Network
reconnection >> websocket
heartbeat >> websocket

# Network to Server Gateway
websocket >> websocket_handler

# Server Internal Architecture
earth_defender_app >> earth_defender_sup
earth_defender_sup >> local_rooms_state
local_rooms_state >> room
room >> player
websocket_handler >> room

# Master-Slave Relationship
room >> slave_handler
slave_handler >> slave_node_1
slave_handler >> slave_node_2
slave_node_1 == slave_node_2  # Synchronization between slaves
room -- election  # Master participates in election
election >> room  # Election result promotes a new master

# Styling for clarity
game_js.style = {'fill': '#3498db', 'stroke': '#2980b9'}
websocket.style = {'fill': '#e67e22', 'stroke': '#d35400'}
room.style = {'fill': '#2ecc71', 'stroke': '#27ae60', 'font_name': 'Georgia'}
master_node.style = {'fill': '#9b59b6', 'stroke': '#8e44ad'}
slave_node_1.style = {'fill': '#f1c40f', 'stroke': '#f39c12'}
slave_node_2.style = {'fill': '#f1c40f', 'stroke': '#f39c12'}