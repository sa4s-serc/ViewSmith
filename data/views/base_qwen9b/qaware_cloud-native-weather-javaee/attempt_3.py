from diagrams import Diagram, Cluster
from diagrams.onprem.container import Kubernetes, Docker
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.network import LoadBalancer, Internet, DNS, Firewall
from diagrams.onprem.iac import Flux, Kustomize, Git
from diagrams.onprem.ci import GithubActions, DockerRegistry
from diagrams.saas.monitoring import Prometheus, Grafana
from diagrams.saas.security import Vault
from diagrams.generic.external import ExternalService
from diagrams.programming.language import Java
from diagrams.programming.framework import JavaEE, SpringBoot

with Diagram(
    "Cloud-Native Weather Service Architecture",
    show_legend=True,
    direction="TB",
    title="Resilient JavaEE Microservice on Kubernetes"
):
    # External Network & Security
    with Cluster("External Network & Security"):
        internet = Internet("Internet")
        firewall = Firewall("Cloud Firewall")
        dns = DNS("DNS / Kubernetes Ingress")
        vault = Vault("Secrets Management (Vault)")
        
        internet >> firewall
        firewall >> dns
        dns >> vault

    # DevOps & GitOps Layer (Flux2)
    with Cluster("DevOps & GitOps (Flux2)", fill="lightyellow", color="orange"):
        git = Git("Git Source (Code/Config)")
        github = GithubActions("CI/CD Pipeline")
        docker_hub = DockerRegistry("Docker Hub / GHCR")
        flux = Flux("Flux Controller")
        kustomize = Kustomize("Kustomize / Overlays")
        
        git --> github
        github --> docker_hub
        flux << git
        flux --> kustomize
        kustomize --> flux

    # Infrastructure Layer (Kubernetes)
    with Cluster("Kubernetes Cluster (Distroless)", fill="lightblue", color="blue"):
        k8s_cluster = Kubernetes("K8s Cluster")
        
        # Production Workload
        with Cluster("Production Overlay"):
            prod_deploy = SpringBoot("WeatherService Deploy")
            
            # Resilience & Observability within K8s
            metrics = Prometheus("Prometheus Metrics")
            health = Prometheus("Health Probes")
            
            prod_deploy >> metrics
            prod_deploy >> health
            
            # Runtime: Payara Micro (Distroless)
            runtime = Docker("Payara Micro / Distroless")
            prod_deploy >> runtime
            
            k8s_cluster >> prod_deploy
            k8s_cluster -.-> kustomize

        # Development Workload (Local Cluster)
        with Cluster("Development Overlay"):
            dev_deploy = SpringBoot("Dev Environment")
            hoverfly = ExternalService("Hoverfly Mock")
            
            dev_deploy << hoverfly
            dev_deploy << kustomize
            
            k8s_cluster >> dev_deploy

    # Application Logic Layer
    with Cluster("Application Tier (JavaEE 8 / MicroProfile)", fill="lightcoral", color="red"):
        weather_service = Java("WeatherService")
        
        # Cache-Aside Pattern
        with Cluster("Cache-Aside Strategy"):
            db_repo = PostgreSQL("PostgreSQL Repo")
            
            weather_service -- db_repo
            
            # Lazy Loading Logic
            weather_service -.- "Lazy Load / Stale-Check"
            
            # Scheduled Updates
            weather_service -.- "Schedule Update"

    # External Dependencies
    with Cluster("External Dependencies"):
        openweathermap = ExternalService("OpenWeatherMap API")
        
        weather_service << openweathermap

    # Connectivity & Interactions
    internet >> dns
    dns >> k8s_cluster
    
    weather_service >> openweathermap
    weather_service << k8s_cluster
    
    weather_service -- db_repo
    weather_service -.- "Timeouts / Retries / Fallback"
    
    k8s_cluster -.-> metrics
    k8s_cluster -.-> health
    
    # Styling
    k8s_cluster.color = "steelblue"
    weather_service.color = "orangered"
    db_repo.color = "darkgreen"
    openweathermap.color = "gold"
    
    # Labels
    weather_service.add_label("MicroProfile 3.2\nFault Tolerance\nCDI")
    k8s_cluster.add_label("Flux2 GitOps\nDistroless Base")