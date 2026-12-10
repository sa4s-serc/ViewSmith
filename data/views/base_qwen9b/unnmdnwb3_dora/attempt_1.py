from diagrams import Diagram, Cluster
from diagrams.onprem.database import MongoDB
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.webserver import Nginx
from diagrams.programming.framework import Gin
from diagrams.onprem.vcs import GitLab
from diagrams.onprem.queue import Kafka
from diagrams.custom import Custom
from diagrams import Box

with Diagram("unnmdnwb3_dora - DORA Metrics Backend Architecture", show=False):
    with Cluster("External Interfaces & Presentation Layer"):
        api_handlers = Custom("API Handlers", "internal/api/handler/*.go", "🛠️")
        connectors = Custom("Connectors", "internal/connectors/*.go", "🔌")
        router = Custom("Router", "internal/api/router.go", "🔄")

    with Cluster("Business Logic & Service Layer"):
        metrics_services = Custom("Metrics Services", "internal/services/metrics/*.go", "🧮")
        trigger_services = Custom("Trigger Services", "internal/services/trigger/*.go", "⚙️")

    with Cluster("Data Access & Domain Layer"):
        dao_layer = Custom("DAOs", "internal/daos/*.go", "🗄️")
        db_service = Custom("DB Service", "internal/database/mongodb", "🔗")
        models = Custom("Models", "internal/models", "📦")
        mongo_db = MongoDB("MongoDB", "Data Store")

    with Cluster("External Sources"):
        gitlab = GitLab("GitLab", "Code & Pipelines")
        prom = Prometheus("Prometheus", "Monitoring & Alerts")

    # Main Entry Point
    main = Custom("main.go", "Entry Point", "🚀")

    # Connections: Presentation to Business
    api_handlers >> metrics_services
    api_handlers >> trigger_services
    router >> api_handlers
    connectors >> api_handlers

    # Connections: Business to Data Access
    metrics_services >> dao_layer
    trigger_services >> dao_layer
    dao_layer >> db_service

    # Connections: Data Access to Database
    db_service >> mongo_db
    dao_layer >> mongo_db

    # Connections: External Sources to Connectors
    gitlab >> connectors
    prom >> connectors

    # Internal Orchestration Flow (Trigger -> Aggregation -> Metrics)
    trigger_services >> metrics_services

    # Style adjustments for clarity
    api_handlers["fontname", "sans-serif"]
    metrics_services["fontname", "sans-serif"]
    dao_layer["fontname", "sans-serif"]
    mongo_db["color", "forestgreen"]
    gitlab["color", "blue"]
    prom["color", "cyan"]