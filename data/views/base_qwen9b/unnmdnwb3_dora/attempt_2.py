from diagrams import Diagram, Cluster, Node
from diagrams.onprem.database import MongoDB
from diagrams.onprem.vcs import GitLab
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.queue import Kafka
from diagrams.programming.language import Go
from diagrams.custom import Custom
from diagrams.onprem.webserver import Nginx
from diagrams.k8s.network import Ingress

with Diagram("unnmdnwb3_dora - DORA Metrics Backend Architecture", show=False, direction="TB", scale=0.8):
    
    # External Sources Cluster
    with Cluster("External Data Sources", "📡"):
        gitlab = GitLab("GitLab", "CI/CD & Code History")
        prom = Prometheus("Prometheus", "Metrics & Alerts")
        kafka = Kafka("Kafka", "Event Stream")

    # Presentation Layer Cluster
    with Cluster("Presentation Layer", "🌐"):
        ingress = Ingress("Ingress", "External Load Balancer")
        api_gateway = Nginx("Nginx", "Reverse Proxy")
        app_entry = Go("main.go", "Application Entry Point")
        handlers = Custom("API Handlers", "internal/api/handler/*.go", "🛠️")
        router = Custom("Router", "internal/api/router.go", "🔄")
        connectors = Custom("Connectors", "internal/connectors/*.go", "🔌")

    # Business Logic Layer Cluster
    with Cluster("Business Logic Layer", "⚙️"):
        metrics_svc = Custom("Metrics Services", "internal/services/metrics/*.go", "🧮")
        trigger_svc = Custom("Trigger Services", "internal/services/trigger/*.go", "⚙️")
        orchestrator = Custom("Orchestrator", "Channels & Concurrency", "🔄")

    # Data Access Layer Cluster
    with Cluster("Data Access Layer", "💾"):
        dao_layer = Custom("DAOs", "internal/daos/*.go", "🗄️")
        db_service = Custom("DB Service", "internal/database/mongodb", "🔗")
        models = Custom("Domain Models", "internal/models", "📦")
        mongo = MongoDB("MongoDB", "NoSQL Data Store", "DORA_Database")

    # Flow Control
    ingress >> api_gateway
    api_gateway >> app_entry
    app_entry >> router
    router >> handlers
    handlers >> connectors
    
    gitlab >> connectors
    prom >> connectors
    kafka >> connectors
    
    connectors >> metrics_svc
    connectors >> trigger_svc
    
    metrics_svc >> orchestrator
    trigger_svc >> orchestrator
    orchestrator >> metrics_svc

    metrics_svc >> dao_layer
    trigger_svc >> dao_layer
    dao_layer >> db_service
    db_service >> mongo
    dao_layer >> models
    models >> handlers

    # Styling
    ingress["fillcolor", "lightblue", "strokecolor", "darkblue"]
    app_entry["fillcolor", "lightyellow", "strokecolor", "orange"]
    handlers["fillcolor", "lightgreen", "strokecolor", "green"]
    metrics_svc["fillcolor", "lightblue", "strokecolor", "blue"]
    trigger_svc["fillcolor", "lightcoral", "strokecolor", "red"]
    dao_layer["fillcolor", "lightgray", "strokecolor", "gray"]
    mongo["fillcolor", "lightgreen", "strokecolor", "green"]
    gitlab["fillcolor", "lightblue", "strokecolor", "blue"]
    prom["fillcolor", "lightcoral", "strokecolor", "red"]