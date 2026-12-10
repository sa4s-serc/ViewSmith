from diagrams import CL, Cloud
from diagrams.aws.general import Client, Internet, Server, Database
from diagrams.programming.language import JavaScript, Erlang, Java
from diagrams.programming.framework import SocketIO
from diagrams.onprem.network import Nginx
from diagrams.programming.flowchart import Proc
from diagrams.aws.network import WebSocket
from diagrams.programming.flowchart import Decision

# Define the diagram
with CL("Earth Defender Architecture", show_labels=True) as graph:
    # ============ CLIENT SIDE ============
    # Browser Client
    client = Client("Browser Client")
    client.note = "Three.js Rendering"
    
    # JavaScript Modules
    main_js = JavaScript("main.js")
    game_js = JavaScript("game.js")
    network_js = JavaScript("gameClient.js")
    dom_js = JavaScript("gameDOMHandler.js")
    elements_js = JavaScript("gameElements.js")
    
    # ============ SERVER SIDE ============
    # Infrastructure & Discovery
    http_server = Nginx("Nginx")
    http_server.note = "Static Assets & DNS"
    
    # Erlang Application Hierarchy
    app = Erlang("earth_defender_app.erl")
    app.note = "Bootstrapper"
    
    supervisor = Erlang("earth_defender_sup.erl")
    supervisor.note = "Global Supervisor (one_for_one)"
    
    rooms_state = Erlang("local_rooms_state.erl")
    rooms_state.note = "Global State Manager"
    
    room = Erlang("room.erl")
    room.note = "Room State & Logic"
    
    # Networking & Replication
    websocket = WebSocket("websocket_handler.erl")
    websocket.note = "Connection Entry Point"
    
    slave_handler = Erlang("slave_handler.erl")
    slave_handler.note = "Replica Management"
    
    monitors = Erlang("monitors.erl")
    monitors.note = "Process Monitoring (Bully Algo)"
    
    player = Erlang("player.erl")
    player.note = "Session Interface"
    
    # ============ CONNECTIONS & FLOW ============
    
    # Client -> HTTP for Assets
    client -> http_server
    client -> main_js
    
    # Client -> WebSocket for Game
    main_js -> websocket
    network_js -> websocket
    main_js -> network_js
    network_js -> slave_handler
    network_js -> player
    
    # Internal Client Logic Flow
    main_js -> game_js
    game_js -> elements_js
    game_js -> dom_js
    game_js -> room
    room -> game_js
    
    # Server Architecture Flow
    app -> supervisor
    supervisor -> rooms_state
    rooms_state -> room
    rooms_state -> slave_handler
    room -> player
    player -> websocket
    websocket -> room
    
    # Replication & Failover
    room -> monitors
    slave_handler -> monitors
    monitors -> room
    
    # CAP Theorem Note (AP Model)
    graph.add_note("CAP Theorem: AP Mode (Availability & Partition Tolerance)")
    graph.add_note("Master-Slave Replication with Bully Algorithm Failover")
    graph.add_note("Fat Client / Thin Server Paradigm")