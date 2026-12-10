from diagrams import diagrams, Edge, diamond
from diagrams.k8s.compute import Deployment, Pod
from diagrams.k8s.network import Service
from diagrams.k8s.podconfig import ConfigMap, Secret
from diagrams.onprem.container import Docker
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.gitops import Flux
from diagrams.onprem.database import PostgreSQL
from diagrams.saas.logging import Datadog
from diagrams.onprem.monitoring import Prometheus, Grafana

with diagrams.K8s("payara-weather-k8s", show=False):
    # Build artifact
    build = Docker("Docker Build (multi-stage)")

    # GitOps controller
    flux = Flux("Flux GitOps")

    # Repository
    gh = GithubActions("GitHub Actions CI/CD")

    # Workload
    weather_pod = Pod("Payara Micro Pod")
    weather_deployment = Deployment("Weather API (Payara Micro 5.2022.3)")
    weather_service = Service("Weather Service /api/weather")

    # Data layer
    postgres = PostgreSQL("PostgreSQL 11.16")
    cache = ConfigMap("ConfigMap (12-factor config)")

    # Config/Secret
    secret = Secret("Secrets (OWM API key, DB credentials)")

    # Observability
    metrics = Prometheus("Metrics / /metrics")
    health = Grafana("Liveness/Readiness Probes")

    # External OpenWeatherMap integration (REST client with circuit breaker)
    owm = Docker("OpenWeatherMap (external REST)")

    # Dev overlay
    nginx_dev = Docker("Hoverfly API Gateway (dev)")

    # Deployment flow
    gh >> build
    build >> flux
    flux >> weather_deployment
    weather_deployment >> weather_pod
    weather_pod >> weather_service
    weather_deployment >> owm
    weather_pod >> postgres
    weather_pod >> cache
    weather_pod >> secret
    weather_pod >> metrics
    weather_pod >> health
    weather_service >> Datadog("k6 Load Tests")
    weather_deployment >> nginx_dev

diagrams.render("payara_weather_k8s", show=False)