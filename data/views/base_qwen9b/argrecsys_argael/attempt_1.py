from diagrams import Diagram, Cluster
from diagrams.onprem.client import Users
from diagrams.programming.language import Java
from diagrams.generic.storage import Files
from diagrams.generic.web import Gui
from diagrams.onprem.security import Firewall
from diagrams.onprem.storage import Csv
from diagrams.programming.framework import Json
from diagrams.onprem.monitoring import Reports

with Diagram("ARGAEL - Argument Annotation and Evaluation Tool", show_owner=True):
    with Cluster("Client Layer"):
        annotators = Users("Annotators") | clients
        evaluators = Users("Evaluators") | clients
        research = Users("Researchers") | clients
        clients = Users("End Users") | clients

    with Cluster("Application Core (Monolithic Java)") as app_core:
        gui = Gui("ArgaelForm") | styles
        controller = Java("ArgaelController") | styles
        model = Java("ArgumentModel") | styles
        view = Gui("ReportFormatter") | styles
        persistence = Java("DataManager") | styles

        # Internal MVC flow
        controller >> model
        controller >> view
        model >> persistence
        view >> Reports

    with Cluster("Configuration & Data"):
        config = Json("params.json") | styles
        data_lake = Files("data/proposals/*.jsonl") | styles
        hierarchy = Csv("comment_hierarchy.csv") | styles

        # Data Loading
        app_core >> data_lake
        app_core >> hierarchy

    with Cluster("External Integrations"):
        internet = Firewall("Internet") | styles
        external_tools = Users("External Tools") | styles

        clients >> internet
        internet >> app_core

    # Main Architectural Flows
    clients >> gui
    gui >> controller
    controller >> model
    model >> config
    app_core >> view
    view >> Reports

    # Styling for clarity
    app_core.style("fill:#f9f", "stroke:#333", "stroke_width:2")
    clients.style("fill:#ff9", "stroke:#f66")
    config.style("fill:#9cf", "stroke:#39f")
    data_lake.style("fill:#cfc", "stroke:#3c3")