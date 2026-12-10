from diagrams import Cluster, Direction
from diagrams.programming.framework import Flask, NextJs
from diagrams.programming.language import Python, TypeScript
from diagrams.onprem.web import Nginx
from diagrams.onprem.network import Tcp
from diagrams.onprem.database import Uow
from diagrams.programming.flowchart import Start, End, Process, Decision, Document, DataStore
from diagrams import Direction

# Set the direction for the diagram: Right to Left
with Direction(R, L):
    # --- CLIENT LAYER ---
    with Cluster("Frontend / Client Layer"):
        client = NextJs("Client Dashboard", "Next.js")
        state_mgmt = Process("State Management", "Redux Toolkit")
        validation = Process("Validation Engine", "Zod")
        
        # UI Components
        grid = Process("Data Grid", "React Components")
        editor = Process("Payload Editor", "Dialog Editor")
        form = Process("Request Form", "RequestForm")

    # --- API GATEWAY / PROXY ---
    with Cluster("Edge & Gateway"):
        gateway = Nginx("Nginx Reverse Proxy")

    # --- BACKEND CORE ---
    with Cluster("Backend / Execution Engine"):
        server = Flask("Flask API Server", "/scan")
        
        # Attack Logic Modules
        http_attacker = Process("HTTP Attacker", "requests")
        socket_attacker = Process("Socket Attacker", "pwntools")
        
        # Analysis Logic
        validator = Process("Response Validator", "response_check")
        priv_mode = Process("Privilege Mode", "eval / regex")

    # --- DATA FLOW ---
    # Client -> Gateway -> Backend
    client >> gateway >> server
    
    # Internal Backend Flow
    server >> http_attacker
    server >> socket_attacker
    http_attacker >> validator
    socket_attacker >> validator
    server >> priv_mode >> validator
    
    # State Management
    client >> state_mgmt
    state_mgmt >> validation
    validation >> client

    # --- POOL / TARGETS ---
    with Cluster("Target Environment"):
        target_svc = Tcp("Vulnerable Target Service")
        poc_server = Document("PoC Server", "examples/docker-compose.yml")
        
        # Connection
        gateway >> target_svc
        target_svc >> poc_server