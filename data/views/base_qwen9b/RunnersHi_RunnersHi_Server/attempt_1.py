from diagrams import Diagram, Cluster
from diagrams.onprem.network import LoadBalancer, Internet
from diagrams.onprem.database import MySQL
from diagrams.onprem.web import Nginx, NodeJS
from diagrams.programming.language import Python
from diagrams.programming.framework import Flask
from diagrams.onprem.queue import Kafka
from diagrams.onprem.security import Docker
from diagrams.programming.language import JavaScript
from diagrams.onprem.iac import Terraform
from diagrams.programming.flowchart import StartEnd, InputOutput, PredefinedProcess, Decision, End

with Diagram("RunnersHi Server Architecture", show_keys=False, direction="TB"):
    
    # External Actors
    runner_app = InputOutput("Runner Mobile App", client="Mobile Client")
    web_app = InputOutput("Web Dashboard", client="Web Client")
    gps_device = InputOutput("GPS Tracker", client="IoT Device")

    # Network Layer
    lb = LoadBalancer("Nginx Load Balancer / SSL Termination")
    internet = Internet("Public Internet")

    # Application Layer: HTTPRESTful
    with Cluster("HTTP Layer (RESTful API & Auth)") as http_layer:
        auth_controller = PredefinedProcess("Auth Controller\n(JWT, Login, Register)")
        user_controller = PredefinedProcess("User Controller\n(Profile, Badges)")
        record_controller = PredefinedProcess("Record Controller\n(Race Logic, Metrics)")
        ranking_controller = PredefinedProcess("Ranking Controller\n(Leaderboards)")
        api_gateway = PredefinedProcess("API Gateway\n(Express.js Middleware)")
    
    # Application Layer: WebSocketRealTime
    with Cluster("WebSocket Layer (Real-Time Gamification)") as ws_layer:
        socket_hub = PredefinedProcess("Socket.IO Hub\n(Matchmaking, Race Loop)")
        matching_logic = PredefinedProcess("Matchmaking Engine\n(Rooms, Fallback, Sync)")
        race_lifecycle = PredefinedProcess("Race Lifecycle\n(Start, Live Tracking, End)")
    
    # Core Business Logic
    with Cluster("Business Logic & State Management") as logic_layer:
        badge_state_machine = PredefinedProcess("Badge State Machine\n(Binary Flag Evaluation)")
        dummy_generator = PredefinedProcess("Dummy Opponent Generator\n(Historical Stats)")
        data_processor = PredefinedProcess("Data Processor\n(Pace Calc, Path Reconstruction)")

    # Data Access Layer (Models)
    with Cluster("Data Access Layer (Models)") as dal:
        auth_model = PredefinedProcess("AuthModel\n(JWT Validation)")
        matching_model = PredefinedProcess("MatchingModel\n(DB Queries)")
        record_model = PredefinedProcess("RecordModel\n(Geo Data, Metrics)")

    # Database Layer
    mysql_db = MySQL("MySQL Database")
    
    # Infrastructure / DevOps
    with Cluster("Infrastructure & Security") as infra:
        docker_runtime = Docker("Docker Runtime")
        terraform = Terraform("Terraform\n(Infrastructure as Code)")
        security_layer = PredefinedProcess("Security Layer\n(Helmet, Custom Cipher, Custom Error Handler)")

    # Security Vulnerabilities Indicators
    sql_injection_risk = PredefinedProcess("SQL Injection Risk\n(String Concatenation)", color="lightyellow")
    custom_cipher_risk = PredefinedProcess("Crypto Risk\n(Custom Cipher)", color="lightyellow")

    # Connections
    # External Clients
    runner_app ~~~ internet
    web_app ~~~ internet
    gps_device ~~~ internet

    # Internet to LB
    internet ~~~ lb

    # LB to App Layer
    lb >> api_gateway : "HTTPS (REST)"
    lb >> socket_hub : "WebSocket (Socket.IO)"

    # HTTP Layer Internal
    api_gateway >> auth_controller : "Auth Check"
    api_gateway >> user_controller : "User Data"
    api_gateway >> record_controller : "Race Data"
    api_gateway >> ranking_controller : "Ranking Data"
    
    # Shared Security
    security_layer >> auth_controller : "JWT Config"
    security_layer >> record_controller : "Cipher Config"
    security_layer >> mysql_db : "Config"

    # Controllers to Logic
    record_controller >> badge_state_machine : "Race Result"
    record_controller >> data_processor : "Raw Run Data"
    matching_logic >> dummy_generator : "No Match Found"

    # Logic to Access Layer
    badge_state_machine >> matching_model : "Update History"
    data_processor >> record_model : "Save Coordinates"
    ranking_controller >> record_model : "Fetch History"

    # Access Layer to DB
    auth_model >> mysql_db : "User Creds"
    matching_model >> mysql_db : "Race/Run Data"
    record_model >> mysql_db : "Geo/Run Data"

    # WebSocket Specifics
    socket_hub >> matching_logic : "Room Events"
    matching_logic >> race_lifecycle : "Match Found"
    race_lifecycle >> matching_model : "Live Coordinates"
    race_lifecycle >> record_controller : "Race Complete"
    race_lifecycle >> badge_state_machine : "Result Posted"

    # Infrastructure
    container_app = PredefinedProcess("Containerized App")
    docker_runtime >> container_app : "Runtime"
    terraform >> mysql_db : "Provision DB"
    terraform >> lb : "Provision LB"

    # Risk Annotations
    sql_injection_risk -- "High Risk" -- matching_model
    custom_cipher_risk -- "Potential Weakness" -- security_layer