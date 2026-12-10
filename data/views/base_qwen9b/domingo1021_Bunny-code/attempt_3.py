from diagrams import Diagram, Cluster
from diagrams.onprem.client import Users
from diagrams.onprem.webapp import Webserver
from diagrams.onprem.database import MySQL, Redis, InfluxDB
from diagrams.onprem.storage import S3
from diagrams.onprem.network import LoadBalancer, SSH
from diagrams.onprem.iac import Docker
from diagrams.generic.os import Linux
from diagrams.generic.network import Internet
from diagrams.programming.language import NodeJS
from diagrams.programming.framework import Express, SocketIO
from diagrams.k8s.compute import Pod

with Diagram("Bunny Code: Distributed Collaborative Coding Platform", show_keys=False, direction="TB", ratio="scale"):
    
    # --- Client Layer ---
    with Cluster("Client Layer"):
        UserClient = Users("User Workspace Client")
        BattleClient = Users("Battle Valley Client")

    # --- Edge & Gateway Layer ---
    with Cluster("Edge & Gateway Layer"):
        ALB = LoadBalancer("ALB (Load Balancer)")
        RESTGW = Webserver("Express REST API Gateway")
        WS = Webserver("Socket.IO WebSocket Gateway")
        CDN = LoadBalancer("CDN (Static Assets)")

    # --- Application Layer (Distributed Docker Hosts) ---
    with Cluster("Application Layer (Docker Hosts)") as AppLayer:
        # Main Application Service
        MainServer = Docker("Main App Server")
        with Cluster("Node.js Services"):
            AuthSvc = Server("Auth Service (JWT)")
            ProjectSvc = Server("Project Service")
            BattleSvc = Server("Battle Service")
            
        with Cluster("Real-time Logic"):
            SocketHub = Server("Socket Hub (Singleton)")
            EditorCtrl = Server("Editor Controller")
            BattleCtrl = Server("Battle Controller")
            
        # Sandbox Infrastructure
        with Cluster("Distributed Sandboxing"):
            RemoteHost = Docker("Remote Host Node")
            with Cluster("Node Management"):
                NodeSelector = Server("Node Selector (Prometheus)")
            with Cluster("Execution Environment"):
                SandboxContainer = Pod("Sandbox Container")
                DockerDaemon = Docker("Docker Daemon")
                CompilationRes = Server("Compilation Result")
                CodeTemp = Server("Remote Code Temp")

    # --- Data Persistence Layer ---
    with Cluster("Data Persistence Layer"):
        MySQLDB = MySQL("MySQL (Users, Projects, Battles)")
        InfluxDB = InfluxDB("InfluxDB (Time-Series Replay)")
        RedisCache = Redis("Redis (Cache, Locks, Sessions)")
        S3Storage = S3("AWS S3 (Files, Archives)")

    # --- Flow Connections ---
    
    # Client to Edge
    UserClient >> CDN
    BattleClient >> CDN
    UserClient >> RESTGW
    BattleClient >> RESTGW
    UserClient >> WS
    BattleClient >> WS

    # Edge to App
    RESTGW >> AuthSvc
    RESTGW >> ProjectSvc
    RESTGW >> BattleSvc
    
    WS >> SocketHub
    SocketHub >> EditorCtrl
    SocketHub >> BattleCtrl

    # App Internal Logic
    SocketHub >> RedisCache
    AuthSvc >> MySQLDB
    ProjectSvc >> MySQLDB
    BattleSvc >> MySQLDB
    BattleSvc >> RedisCache  # Live sync state

    # Sandbox Execution Flow
    EditorCtrl >> RemoteHost
    BattleCtrl >> RemoteHost
    
    RemoteHost >> NodeSelector
    NodeSelector >> DockerDaemon
    DockerDaemon >> SandboxContainer
    
    # Code Execution & Transfer
    SandboxContainer >> CodeTemp
    CodeTemp >> CompilationRes
    SandboxContainer >> InfluxDB  # Replay logs
    
    # Results Feedback
    CompilationRes >> SocketHub
    InfluxDB >> EditorCtrl  # For playback
    RedisCache >> SocketHub  # For locking/unlocking

    # External Dependencies
    NodeSelector >> Internet
    S3Storage >> Internet