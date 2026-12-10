from diagrams import Diagram, Cluster
from diagrams.onprem.container import Kubernetes
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.network import LoadBalancer, Internet
from diagrams.onprem.iac import Terraform, Kustomize, Flux
from diagrams.onprem.ci import GithubActions
from diagrams.saas.monitoring import Prometheus
from diagrams.generic import ExternalService
from diagrams.programming.language import Java
from diagrams.programming.framework import Spring

with Diagram(
    "Cloud-Native Weather Service Architecture",
    show_legend=True,
    direction="TB"
):
    # Infrastructure & DevOps Layer
    with Cluster("DevOps & GitOps (Flux2)"):
        github = GithubActions("GitHub Actions / GHCR")
        kustomize = Kustomize("Kustomize / Flux2")
        terraform = Terraform("Terraform / ConfigMaps")
        k8s_cluster = Kubernetes("Kubernetes Cluster (Distroless)")
        
        github --> kustomize
        kustomize --> k8s_cluster
        terraform --> k8s_cluster
        k8s_cluster -.-> github

    # Networking & Ingress
    with Cluster("Ingress & Networking"):
        lb = LoadBalancer("ALB / Ingress")
        internet = Internet("External Traffic")
        
        internet >> lb
        lb >> k8s_cluster

    # Application Tier
    with Cluster("Application Tier (MicroProfile 3.2)"):
        weather_service = Java("WeatherService (JavaEE 8)")
        
        with Cluster("Resilience Patterns"):
            health_check = ExternalService("Health Checks (/health)")
            metrics = Prometheus("Prometheus Metrics")
            
            weather_service >> health_check
            weather_service -- metrics
            
            # Decorator Pattern (Fault Tolerance)
            weather_service -.- "Timeouts/Retries/Fallbacks"

        weather_service << k8s_cluster

    # Data Persistence Layer
    with Cluster("Data Persistence Layer"):
        postgres = PostgreSQL("PostgreSQL (Cache-Aside)")
        
        weather_service -- postgres

    # External Dependencies
    with Cluster("External Dependencies"):
        openweathermap = ExternalService("OpenWeatherMap API")
        hoverfly = ExternalService("Hoverfly (Dev Mock)")
        
        weather_service << openweathermap
        weather_service << hoverfly

    # Styling
    k8s_cluster.color = "lightblue"
    weather_service.color = "lightcoral"
    postgres.color = "lightgreen"
    openweathermap.color = "yellow"
    hoverfly.color = "lightyellow"
    
    # Annotations for specific patterns
    weather_service.add_label("MicroProfile CDI")
    weather_service.add_label("Cache-Aside Strategy")
    k8s_cluster.add_label("gcr.io/distroless/java:11")