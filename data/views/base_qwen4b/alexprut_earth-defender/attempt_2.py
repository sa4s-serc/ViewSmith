from diagrams from diagrams import CL, Cloud
from diagrams.aws.general import Client, Internet, Server, Database
from diagrams.programming.language import JavaScript, Erlang, Java
from diagrams.programming.framework import SocketIO
from diagrams.onprem.network import Nginx
from diagrams.programming.flowchart import Proc
from diagrams.aws.network import WebSocket
from diagrams.programming.flowchart import Decision
from diagrams.aws.general import Firewall

# Define the diagram
with CL("Earth Defender Architecture", style="black", show_labels=True) as graph:
    
    # ============ CLIENT SIDE ============
    # Browser Client (Three.js Rendering)
    client = Client("Browser Client")
    client.note = "Three.js Rendering"
    client.style = "black"
    
    # JavaScript Modules
    main_js = JavaScript("main.js")
    main_js.note = "Initialization Core"
    main_js.style = "black"
    
    game_js = JavaScript("game.js")
    game_js.note = "Game Logic & Physics"
    game_js.style = "black"
    
    network_js = JavaScript("gameClient.js")
    network_js.note = "Network Layer & Reconnection"
    network_js.style = "black"
    
    dom_js = JavaScript("gameDOMHandler.js")
    dom_js.note = "UI Binding"
    dom_js.style = "black"
    
    elements_js = JavaScript("gameElements.js")
    elements_js.note = "Asset Factory"
    elements_js.style = "black"
    
    # ============ SERVER INFRASTRUCTURE ============
    # Infrastructure & Discovery
    http_server = Nginx("Nginx")
    http_server.note = "Static Assets & DNS Discovery"
    http_server.style = "black"
    
    firewall = Firewall("Firewall")
    firewall.note = "Network Security"
    firewall.style = "black"
    
    # Erlang Application Hierarchy
    app = Erlang("earth_defender_app.erl")
    app.note = "Bootstrapper"
    app.style = "black"
    
    supervisor = Erlang("earth_defender_sup.erl")
    supervisor.note = "Global Supervisor (one_for_one)"
    supervisor.style = "black"
    
    rooms_state = Erlang("local_rooms_state.erl")
    rooms_state.note = "Global State Manager"
    rooms_state.style = "black"
    
    room = Erlang("room.erl")
    room.note = "Room State & Logic"
    room.style = "black"
    
    # Networking & Replication
    websocket = WebSocket("websocket_handler.erl")
    websocket.note = "Connection Entry Point"
    websocket.style = "black"
    
    slave_handler = Erlang("slave_handler.erl")
    slave_handler.note = "Replica Management"
    slave_handler.style = "black"
    
    monitors = Erlang("monitors.erl")
    monitors.note = "Process Monitoring & Failover"
    monitors.style = "black"
    
    player = Erlang("player.erl")
    player.note = "Session Interface"
    player.style = "black"
    
    # ============ CONNECTIONS & FLOW ============
    
    # Client -> HTTP for Assets
    client -> http_server
    client -> main_js
    
    # Client -> WebSocket for Game Logic
    main_js -> websocket
    network_js -> websocket
    
    # Client Internal Logic Flow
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
    
    # External Connectivity
    firewall -> internet = Internet("Internet")
    http_server -> internet
    
    # CAP Theorem Note (AP Model)
    graph.add_note("CAP Theorem: AP Mode (Availability & Partition Tolerance)", color="red", fontcolor="blue")
    graph.add_note("Master-Slave Replication with Bully Algorithm Failover", color="orange", fontcolor="blue")
    graph.add_note("Fat Client / Thin Server Paradigm", color="green", fontcolor="blue")