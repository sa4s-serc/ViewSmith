from diagrams import Clue, Cloud, Database, Raw, Box
from diagrams.aws.general import Client, Server
from diagrams.onprem.vcs import Gitlab, Github
from diagrams.onprem.database import MongoDB
from diagrams.onprem.monitoring import Prometheus
from diagrams.k8s.controlplane import Kubernetes, Kubelet
from diagrams.onprem.container import Docker
from diagrams.programming.language import Go
from diagrams.onprem.iac import Helm
from diagrams.onprem.network import Nginx
from diagrams.elastic.elasticsearch import Kibana
from diagrams.onprem.cdn import CloudFront, Cloudflare

# Create the architecture diagram using a layered flowchart approach
with Clue("DORA Architecture View", "A4"):
    # Infrastructure and External Systems Layer
    external_systems = Box("External Systems", fill="#f0f0f0", border_color="#333")
    external_systems += Gitlab("GitLab (CI/CD, Repos)") + Cloudflare("CDN/Cache")
    external_systems += Prometheus("Prometheus (Metrics/Alerts)")
    external_systems += CloudFront("CloudFront (Optional CDN)")
    external_systems += MongoDB("MongoDB (Data Storage)")

    # Container and Orchestration Layer
    container_orchestration = Box("Container & Orchestration", fill="#e0f7fa", border_color="#00acc1")
    container_orchestration += Docker("Docker (Containerization)")
    container_orchestration += Kubernetes("Kubernetes Cluster") + Kubelet("Kubelet")
    container_orchestration += Helm("Helm (Deployment Manager)")

    # Application Layer
    application_layer = Box("Application Layer", fill="#fff9c4", border_color="#fbc02d")
    application_layer += Nginx("Nginx (Ingress/Load Balancer)")
    application_layer += Go("Go Application (Gin Framework)")
    application_layer += Raw("REST API Endpoints")
    application_layer += Box("Services", fill="#fff59d", border_color="#fbc02d") + "Metrics Calculators" + "Data Aggregators"
    application_layer += Box("DAOs", fill="#fff59d", border_color="#fbc02d") + "Repository Pattern"

    # Development and Monitoring Layer
    monitoring_development = Box("Monitoring & Development", fill="#c8e6c9", border_color="#4caf50")
    monitoring_development += Kibana("Kibana (Visualization)")
    monitoring_development += Prometheus("Application Metrics")
    monitoring_development += Raw("CI/CD Pipeline")

    # Connections
    external_systems +--> container_orchestration +--> application_layer +--> monitoring_development

    # Specific Data Flow Annotations
    application_layer +--> external_systems
    application_layer +--> monitoring_development

    # Styling for Metadata
    external_systems.style = "box"
    container_orchestration.style = "box"
    application_layer.style = "box"
    monitoring_development.style = "box"