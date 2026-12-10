from diagrams import Diagram, Cluster
from diagrams.onprem.network import LoadBalancer, Internet
from diagrams.onprem.database import MySQL
from diagrams.onprem.web import Nginx, NodeJS
from diagrams.programming.language import Python, JavaScript
from diagrams.onprem.iac import Terraform
from diagrams.programming.flowchart import StartEnd, InputOutput, PredefinedProcess, Decision, End
from diagrams.onprem.security import Firewall, Docker
from diagrams.onprem.logging import NginxLog

with Diagram("RunnersHi Server Architecture", show_keys=False, direction="TB"):

    # --- External Actors ---
    mobile_app = InputOutput("Runner Mobile App", client="Mobile Client")
    web_dashboard = InputOutput("Web Dashboard", client="Web Client")
    gps_tracker = InputOutput("GPS Tracker", client="IoT Device")

    # --- Network Layer ---
    public_internet = Internet("Public Internet")
    ssl_termination = Nginx("Nginx / SSL Termination")
    firewall = Firewall("Security Firewall")

    # --- Application Layer ---
    # HTTP Layer (RESTful)
    with Cluster("HTTP Layer (RESTful API & Auth)") as http_cluster:
        express_server = NodeJS("Express.js Server")
        api_gateway = PredefinedProcess("API Gateway\n(Middleware, Helmet)")
        auth_controller = PredefinedProcess("Auth Controller\n(JWT, Login, Register)")
        user_controller = PredefinedProcess("User Controller\n(Profile, Badges)")
        record_controller = PredefinedProcess("Record Controller\n(Race Logic, Metrics)")
        ranking_controller = PredefinedProcess("Ranking Controller\n(Leaderboards)")

    # WebSocket Layer (Real-Time Gamification)
    with Cluster("WebSocket Layer (Real-Time Gamification)") as ws_cluster:
        socket_io = PredefinedProcess("Socket.IO Hub\n(Matchmaking, Race Loop)")
        matching_engine = PredefinedProcess("Matchmaking Engine\n(Rooms, Fallback, Sync)")
        race_lifecycle = PredefinedProcess("Race Lifecycle\n(Start, Live Tracking, End)")

    # --- Business Logic & State ---
    with Cluster("Business Logic & State Management") as logic_cluster:
        badge_machine = PredefinedProcess("Badge State Machine\n(Binary Flag Eval)")
        dummy_generator = PredefinedProcess("Dummy Opponent Generator\n(Historical Stats)")
        data_processor = PredefinedProcess("Data Processor\n(Pace Calc, Path Reconstruction)")

    # --- Data Access Layer (Models) ---
    with Cluster("Data Access Layer (Models)") as dal_cluster:
        auth_model = PredefinedProcess("AuthModel\n(JWT Validation)")
        matching_model = PredefinedProcess("MatchingModel\n(DB Queries)")
        record_model = PredefinedProcess("RecordModel\n(Geo Data, Metrics)")

    # --- Database Layer ---
    mysql_database = MySQL("MySQL Database")

    # --- Infrastructure & Security ---
    with Cluster("Infrastructure & Security") as infra_cluster:
        docker_runtime = Docker("Docker Runtime")
        container_app = PredefinedProcess("Containerized App")
        terraform = Terraform("Terraform\n(Infrastructure as Code)")
        custom_cipher = PredefinedProcess("Custom Cipher\n(Password Hashing)", color="lightyellow")
        error_handler = PredefinedProcess("Error Handler\n(Standardized Responses)")

    # --- Risk Indicators ---
    sql_injection_risk = PredefinedProcess("SQL Injection Risk\n(String Concatenation)", color="lightyellow")

    # --- Connections ---

    # External Clients connect through Internet
    mobile_app ~~~ public_internet
    web_dashboard ~~~ public_internet
    gps_tracker ~~~ public_internet

    # Network Flow
    public_internet >> firewall : "Traffic"
    firewall >> ssl_termination : "HTTPS/HTTP"
    ssl_termination >> express_server : "Forward Requests"

    # HTTP Application Flow
    express_server >> api_gateway : "Routing"
    api_gateway >> auth_controller : "Auth Check"
    api_gateway >> user_controller : "User Data"
    api_gateway >> record_controller : "Race Data"
    api_gateway >> ranking_controller : "Ranking Data"

    # Shared Security & Config
    custom_cipher >> auth_controller : "Hash Logic"
    custom_cipher >> error_handler : "Error Config"
    error_handler >> express_server : "Response Formatting"

    # Controllers to Logic
    record_controller >> badge_machine : "Race Result"
    record_controller >> data_processor : "Raw Run Data"
    matching_engine >> dummy_generator : "No Match Found"

    # Logic to Access Layer
    badge_machine >> matching_model : "Update History"
    data_processor >> record_model : "Save Coordinates"
    ranking_controller >> record_model : "Fetch History"

    # Access Layer to Database
    auth_model >> mysql_database : "User Creds"
    matching_model >> mysql_database : "Race/Run Data"
    record_model >> mysql_database : "Geo/Run Data"
    # Highlight the risky connection
    matching_model -- "Risk: String Concat" -- sql_injection_risk
    sql_injection_risk -- "High Risk" -- mysql_database

    # WebSocket Specifics
    socket_io >> matching_engine : "Room Events"
    matching_engine >> race_lifecycle : "Match Found"
    race_lifecycle >> matching_model : "Live Coordinates"
    race_lifecycle >> record_controller : "Race Complete"
    race_lifecycle >> badge_machine : "Result Posted"

    # Infrastructure
    terraform >> mysql_database : "Provision DB"
    terraform >> ssl_termination : "Provision LB"
    docker_runtime >> container_app : "Runtime"
    container_app >> express_server : "Host"
    container_app >> socket_io : "Host"
    
    # Logging
    express_server >> NginxLog("Nginx Log")
    socket_io >> NginxLog("Socket Log")