from diagrams import Diagram, Cluster
from diagrams.onprem.network import Internet, LoadBalancer
from diagrams.onprem.database import MySQL
from diagrams.programming.language import NodeJS
from diagrams.programming.flowchart import StartEnd, InputOutput, PredefinedProcess, Decision, End
from diagrams.onprem.security import Firewall
from diagrams.generic.network import Cloud

with Diagram("RunnersHi Server Architecture", show_keys=False, direction="TB", scale=1.2):

    # --- External Actors & Clients ---
    mobile_app = InputOutput("Runner Mobile App", client="Mobile Client")
    web_dashboard = InputOutput("Web Dashboard", client="Web Client")
    gps_tracker = InputOutput("GPS Tracker", client="IoT Device")

    # --- Network & Security Layer ---
    public_internet = Internet("Public Internet")
    ssl_termination = LoadBalancer("Nginx / SSL Termination")
    security_firewall = Firewall("Security Firewall")
    security_layer = Cloud("Security Layer\n(Helmet, Custom Cipher)")

    # --- Application Layer ---
    # HTTP Layer (RESTful API & Auth)
    with Cluster("HTTP Layer (RESTful API & Auth)") as http_cluster:
        express_server = NodeJS("Express.js Server\n(v4)")
        api_gateway = PredefinedProcess("API Gateway\n(Middleware, Helmet)")
        auth_controller = PredefinedProcess("Auth Controller\n(JWT, Login, Register)")
        user_controller = PredefinedProcess("User Controller\n(Profile, Badges)")
        record_controller = PredefinedProcess("Record Controller\n(Race Logic, Metrics)")
        ranking_controller = PredefinedProcess("Ranking Controller\n(Leaderboards)")
        error_handler = PredefinedProcess("Error Handler\n(Standardized Responses)")

    # WebSocket Layer (Real-Time Gamification)
    with Cluster("WebSocket Layer (Real-Time Gamification)") as ws_cluster:
        socket_io_hub = PredefinedProcess("Socket.IO Hub\n(Matchmaking, Race Loop)")
        matching_engine = PredefinedProcess("Matchmaking Engine\n(Rooms, Fallback, Sync)")
        race_lifecycle = PredefinedProcess("Race Lifecycle\n(Start, Live Tracking, End)")

    # --- Business Logic & State Management ---
    with Cluster("Business Logic & State Management") as logic_cluster:
        badge_machine = PredefinedProcess("Badge State Machine\n(Binary Flag Eval)")
        dummy_generator = PredefinedProcess("Dummy Opponent Generator\n(Historical Stats)")
        data_processor = PredefinedProcess("Data Processor\n(Pace Calc, Path Reconstruction)")

    # --- Data Access Layer (Models) ---
    with Cluster("Data Access Layer (Models)") as dal_cluster:
        auth_model = PredefinedProcess("AuthModel\n(JWT Validation)")
        matching_model = PredefinedProcess("MatchingModel\n(DB Queries)")
        record_model = PredefinedProcess("RecordModel\n(Geo Data, Metrics)")
        risk_indicator = PredefinedProcess("Risk: SQL Injection\n(String Concatenation)", color="lightyellow")

    # --- Database Layer ---
    mysql_database = MySQL("MySQL Database\n(promise-mysql)")

    # --- Infrastructure & Deployment ---
    with Cluster("Infrastructure & Security") as infra_cluster:
        docker_runtime = PredefinedProcess("Docker Runtime")
        terraform = PredefinedProcess("Terraform\n(Infrastructure as Code)")

    # --- Connections: Client to Server ---
    mobile_app ~~~ public_internet
    web_dashboard ~~~ public_internet
    gps_tracker ~~~ public_internet

    public_internet >> security_firewall : "Traffic"
    security_firewall >> ssl_termination : "HTTPS/HTTP"
    ssl_termination >> express_server : "Forward Requests"

    # --- Connections: HTTP Layer Flow ---
    express_server >> api_gateway : "Routing"
    api_gateway >> auth_controller : "Auth Check"
    api_gateway >> user_controller : "User Data"
    api_gateway >> record_controller : "Race Data"
    api_gateway >> ranking_controller : "Ranking Data"

    # Security & Error Handling
    security_layer >> auth_controller : "Hash Logic"
    error_handler >> express_server : "Response Formatting"

    # --- Connections: Controllers to Logic ---
    record_controller >> badge_machine : "Race Result"
    record_controller >> data_processor : "Raw Run Data"
    matching_engine >> dummy_generator : "No Match Found"
    socket_io_hub >> matching_engine : "Room Events"

    # --- Connections: Logic to Models ---
    badge_machine >> matching_model : "Update History"
    data_processor >> record_model : "Save Coordinates"
    ranking_controller >> record_model : "Fetch History"

    # --- Connections: Models to Database (with Risk Highlight) ---
    auth_model >> mysql_database : "User Creds"
    matching_model >> mysql_database : "Race/Run Data"
    record_model >> mysql_database : "Geo/Run Data"
    
    # Highlight the risky connection specifically
    matching_model -.- risk_indicator : "Risk: String Concat"
    risk_indicator -.- mysql_database : "High Risk"

    # --- WebSocket Specifics ---
    matching_engine >> race_lifecycle : "Match Found"
    race_lifecycle >> matching_model : "Live Coordinates"
    race_lifecycle >> record_controller : "Race Complete"
    race_lifecycle >> badge_machine : "Result Posted"

    # --- Infrastructure Connections ---
    terraform >> mysql_database : "Provision DB"
    terraform >> ssl_termination : "Provision LB"
    docker_runtime >> express_server : "Host"
    docker_runtime >> socket_io_hub : "Host"