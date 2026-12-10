from diagrams import Diagram, Cluster, Subgraph
from diagrams.onprem.client import Users
from diagrams.programming.language import Java
from diagrams.onprem.storage import Csv, Jsonl
from diagrams.generic.data import Data
from diagrams.generic.config import Config
from diagrams.onprem.network import InternetGateway
from diagrams.generic.web import WebInterface
from diagrams.onprem.monitoring import Reports

with Diagram("ARGAEL - Argument Annotation and Evaluation Tool", show_owner=True, direction="TB", rankdir="TB"):
    # Define Styles
    user_style = "fill:#ff9,stroke:#f66,stroke_width:2"
    app_style = "fill:#f9f,stroke:#333,stroke_width:2"
    data_style = "fill:#cfc,stroke:#3c3,stroke_width:1"
    config_style = "fill:#9cf,stroke:#39f,stroke_width:1"

    # 1. Client Layer
    with Cluster("Client Layer"):
        annotators = Users("Annotators")
        evaluators = Users("Evaluators")
        researchers = Users("Researchers")
        clients = annotators + evaluators + researchers

    # 2. Application Core (Monolithic Java)
    with Subgraph("Application Core (Monolithic Java)", "exec/Argael.jar", app_style):
        with Cluster("MVC Architecture"):
            gui = WebInterface("ArgaelForm")
            controller = Java("ArgaelController")
            model = Java("ArgumentModel")
            view = WebInterface("ReportFormatter")
            persistence = Java("DataManager")

            # Internal MVC Flow
            controller >> model
            controller >> view
            model >> persistence
            view >> Reports

    # 3. Configuration & Data
    with Cluster("Configuration & Data"):
        config = Config("params.json")
        data_lake = Jsonl("data/proposals/*.jsonl")
        hierarchy = Csv("comment_hierarchy.csv")
        data_root = Data("data Root")

        # Relationships
        app_style
        data_root >> data_lake
        data_root >> hierarchy

    # 4. External Integrations
    with Cluster("External Integrations"):
        internet = InternetGateway("Internet Gateway")
        external_tools = Users("External Tools")

    # Main Architectural Flows
    # Clients interact via GUI
    clients >> gui
    gui >> controller
    
    # Controller processes data from Data Lake
    data_lake >> controller
    hierarchy >> controlle
    config << model
    
    # Application outputs reports
    view >> Reports
    
    # Styling
    clients.style(user_style)
    app_core.style(app_style)
    config.style(config_style)
    data_lake.style(data_style)