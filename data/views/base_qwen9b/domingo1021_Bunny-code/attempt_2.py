from diagrams import Diagram, Cluster
from diagrams.onprem.client import Users
from diagrams.onprem.webapp import Webserver
from diagrams.onprem.container import Docker
from diagrams.onprem.iac import DockerCompose
from diagrams.onprem.database import MySQL, InfluxDB, Redis
from diagrams.onprem.storage import S3
from diagrams.onprem.network import SSH, LoadBalancer
from diagrams.onprem.iac import DockerCompose
from diagrams.programming.language import NodeJS
from diagrams.generic.os import Linux
from diagrams.generic.network import Internet

with Diagram("Bunny Code: Distributed Collaborative Coding Platform", show_keys=False, direction="TB", ratio="scale"):
    
    # --- Client Layer ---
    with Cluster("Client Layer"):
        UserDesktop = Users("User Workspace")
        MobileApp = Users("Battle Valley App")
        Browser = Users("Browser Client")

    # --- Edge & Gateway Layer ---
    with Cluster("Edge & Gateway Layer"):
        ALB = LoadBalancer("ALB (Entry Point)")
        CDN = LoadBalancer("CDN (Static Assets)")
        
        APIGW = Webserver("REST API Gateway (Express)")
        WSGateway = Webserver("WebSocket Gateway (Socket.IO)")

    # --- Application Layer (Docker Hosts) ---
    with Cluster("Application Layer (Docker Hosts)") as AppCluster:
        # Main Application Server
        MainAppServer = Docker("Main App Server (Node.js)")
        
        with Cluster("Node.js Services (Express)"):
            AuthSvc = Server("Auth Service (JWT)")
            ProjectSvc = Server("Project Service")
            BattleSvc = Server("Battle Service")
            
        with Cluster("Real-time Logic (Socket.IO)"):
            SocketHub = Server("Socket Hub (Singleton)")
            EditorCtrl = Server("Editor Controller")
            BattleCtrl = Server("Battle Controller")
            
        # Sandbox Infrastructure
        with Cluster("Distributed Sandboxing"):
            RemoteHost = Docker("Remote Host Node")
            with Cluster("Node Management"):
                NodeSelector = Server("Node Selector (Prometheus Metrics)")
                SSHManager = SSH("SSH Manager")
            with Cluster("Execution Environment"):
                SandboxContainer = Docker("Sandbox Container")
                DockerDaemon = Docker("Docker Daemon")
                
            CodeFile = Server("Remote Code Temp File")
            CompilationResult = Server("Compilation Result")

    # --- Data Layer ---
    with Cluster("Data Persistence Layer"):
        MySQLDB = MySQL("MySQL (Users, Projects, Battles)")
        InfluxDB = InfluxDB("InfluxDB (Time-Series Replay Logs)")
        RedisCache = Redis("Redis (Cache, Sessions, Locks)")
        S3Storage = S3("AWS S3 (Files, Archives)")

    # --- Flow Connections ---
    
    # Client to Edge
    UserDesktop >> CDN
    MobileApp >> CDN
    Browser >> APIGW
    Browser >> WSGateway

    # Edge to App
    APIGW >> AuthSvc
    APIGW >> ProjectSvc
    APIGW >> BattleSvc
    
    WSGateway >> SocketHub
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
    SandboxContainer >> CodeFile
    CodeFile >> CompilationResult
    SandboxContainer >> InfluxDB  # Replay logs
    
    # Results Feedback
    CompilationResult >> SocketHub
    InfluxDB >> EditorCtrl  # For playback
    RedisCache >> SocketHub  # For locking/unlocking

    # External Dependencies
    NodeSelector >> Internet
    S3Storage >> Internet