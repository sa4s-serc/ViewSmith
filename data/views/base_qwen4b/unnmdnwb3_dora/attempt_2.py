from diagrams import Clue, Cloud, Database, Raw, Box, Flow
from diagrams.aws.general import Client
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.database import MongoDB
from diagrams.k8s.controlplane import Kubernetes
from diagrams.onprem.container import Docker
from diagrams.programming.language import Go
from diagrams.onprem.iac import Helm
from diagrams.onprem.network import Nginx
from diagrams.onprem.ci import GitlabCI
from diagrams.elastic.elasticsearch import Kibana
from diagrams.elastic.observability import Uptime
from diagrams.onprem.monitoring import Prometheus as PrometheusApp
from diagrams.gcp.ml import AutoML

# Create the architecture diagram using a layered flowchart approach
with Clue("DORA Backend Architecture", "A4"):
    # External Systems
    external_systems = Box("External Systems", fill="#f0f0f0", border_color="#333")
    external_systems += Gitlab("GitLab (VCS, CI/CD)") + Prometheus("Prometheus (Alerts)")
    
    # Infrastructure Layer
    infrastructure_layer = Box("Infrastructure Layer", fill="#e0f7fa", border_color="#00acc1")
    infrastructure_layer += Docker("Docker (Containerization)")
    infrastructure_layer += Kubernetes("Kubernetes Cluster") + Helm("Helm (Deployment)")
    
    # Application Layer
    application_layer = Box("Application Layer", fill="#fff9c4", border_color="#fbc02d")
    application_layer += Nginx("Nginx (Ingress)")
    application_layer += Go("Go Backend (Gin)")
    application_layer += Raw("REST API Endpoints")
    application_layer += Box("Services", fill="#fff59d", border_color="#fbc02d") + "Metrics Calculators" + "Data Aggregators"
    application_layer += Box("DAOs", fill="#fff59d", border_color="#fbc02d") + "Repository Pattern"
    
    # Data Storage
    data_storage = Box("Data Storage", fill="#e8f5e9", border_color="#4caf50")
    data_storage += MongoDB("MongoDB (History & Metrics)")
    
    # Monitoring & Observability
    monitoring = Box("Monitoring & Observability", fill="#c8e6c9", border_color="#4caf50")
    monitoring += PrometheusApp("App Metrics")
    monitoring += Kibana("Kibana (Visualization)")
    monitoring += AutoML("AutoML (Optional)")
    
    # Connections
    external_systems +--> infrastructure_layer
    infrastructure_layer +--> application_layer
    application_layer +--> data_storage
    application_layer +--> monitoring
    data_storage +--> application_layer
    PrometheusApp +--> monitoring
    GitlabCI +--> external_systems
    Uptime +--> infrastructure_layer
    
    # Styling for Metadata
    external_systems.style = "box"
    infrastructure_layer.style = "box"
    application_layer.style = "box"
    data_storage.style = "box"
    monitoring.style = "box"