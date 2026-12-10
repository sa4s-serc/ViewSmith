from diagrams import Diagram, Cluster
from diagrams.onprem.client import Users
from diagrams.programming.language import Java
from diagrams.generic.web import Gui
from diagrams.generic.storage import Data
from diagrams.onprem.storage import Csv
from diagrams.programming.framework import Json
from diagrams.onprem.monitoring import Reports

with Diagram("ARGAEL - Argument Annotation and Evaluation Tool", show_owner=True):
    with Cluster("Client Layer"):
        annotators = Users("Annotators")
        evaluators = Users("Evaluators")
        researchers = Users("Researchers")
        clients = annotators + evaluators + researchers

    with Cluster("Application Core (Monolithic Java)") as app_core:
        gui = Gui("ArgaelForm")
        controller = Java("ArgaelController")
        model = Java("ArgumentModel")
        view = Gui("ReportFormatter")
        persistence = Java("DataManager")

        # Internal MVC flow
        controller >> model
        controller >> view
        model >> persistence
        view >> Reports

    with Cluster("Configuration & Data"):
        config = Json("params.json")
        data_lake = Data("data/proposals/*.jsonl")
        hierarchy = Csv("comment_hierarchy.csv")

        # Data Loading
        app_core >> data_lake
        app_core >> hierarchy
        model << config

    with Cluster("External Integrations"):
        internet = Gui("Internet Gateway")
        external_tools = Users("External Tools")

        clients >> internet
        internet >> app_core

    # Main Architectural Flows
    clients >> gui
    gui >> controller
    controller >> model
    model << config
    app_core >> view
    view >> Reports

    # Styling for clarity
    app_core.style("fill:#f9f", "stroke:#333", "stroke_width:2")
    clients.style("fill:#ff9", "stroke:#f66")
    config.style("fill:#9cf", "stroke:#39f")
    data_lake.style("fill:#cfc", "stroke:#3c3")