from diagrams import Diagram, Cluster
from diagrams.onprem.container import Kubernetes
from diagrams.onprem.database import PostgreSQL, Redis
from diagrams.onprem.network import ALB, Internet
from diagrams.programming.language import Java
from diagrams.programming.framework import Spring
from diagrams.onprem.iac import Terraform, Helm
from diagrams.onprem.ci import GithubActions
from diagrams.saas.analytics import Prometheus
from diagrams.generic.generic import API, Database, Service, ExternalSystem, Container, DeveloperTools
from diagrams import Box

with Diagram("Cloud-Native Weather Service Architecture", show_legend=True):
    # External Entities
    User = Service("User Client", shape="cylinder")
    OpenWeatherMapAPI = ExternalSystem("OpenWeatherMap API", shape="database")
    HoverflyMock = ExternalSystem("Hoverfly (Mock)", shape="server")

    # Infrastructure Layer (Cloud-Native)
    with Cluster("Infrastructure Layer (Kubernetes)"):
        k8s_cluster = Kubernetes("Kubernetes Cluster")
        
        with Cluster("Ingress & Networking"):
            alb = ALB("ALB / Ingress")
            k8s_cluster <<= alb
            alb >> User

        with Cluster("Application Tier"):
            weather_app = Container("Weather Service (Java/MicroProfile)")
            weather_app << k8s_cluster
            
            # Sidecar Pattern for Dev
            hoverfly_sidecar = Service("Hoverfly Sidecar (Dev)")
            weather_app << hoverfly_sidecar
            
            # Connectors
            weather_app << OpenWeatherMapAPI
            weather_app << HoverflyMock

        # Observability & Resilience
        with Cluster("Observability & Resilience"):
            prometheus = Prometheus("Prometheus Metrics")
            health_endpoints = Service("Health Checks (/health)")
            
            weather_app -- health_endpoints
            health_endpoints -- k8s_cluster
            weather_app -- prometheus

    # Data Layer
    with Cluster("Data Persistence Layer"):
        postgres = PostgreSQL("PostgreSQL (Cache-Aside)")
        redis_cache = Redis("Redis (Optional Cache)")
        
        weather_app -- postgres
        weather_app -- redis_cache

    # DevOps & CI/CD Layer
    with Cluster("DevOps & GitOps (Flux2)"):
        github = GithubActions("GitHub Actions / GHCR")
        terraform = Terraform("Terraform / Flux2")
        helm = Helm("Helm / Kustomize")
        
        github --> terraform
        terraform --> helm
        helm --> k8s_cluster
        k8s_cluster -.-> github

    # Logical Architecture Patterns
    with Cluster("Architectural Patterns"):
        cache_strategy = Box("Cache-Aside Pattern", "Lazy Loading", shape="folder")
        resilience = Box("Fault Tolerance", "Timeouts/Retries/Fallbacks", shape="folder")
        observer = Box("Sidecar/Proxy", "Dev Hoverfly", shape="folder")
        
        cache_strategy >> weather_app
        resilience >> weather_app
        observer >> weather_app

    # Styling
    User.color = "lightblue"
    OpenWeatherMapAPI.color = "yellow"
    HoverflyMock.color = "lightgreen"
    weather_app.color = "lightcoral"
    postgres.color = "lightcyan"
    k8s_cluster.color = "lightgray"