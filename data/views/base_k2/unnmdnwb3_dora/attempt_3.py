from diagrams import Diagram, Edge
from diagrams.generic.blank import Blank
from diagrams.onprem.ci import GitlabCI
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.database import Mongodb
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.container import Docker
from diagrams.onprem.iac import Helm
from diagrams.programming.framework import Gin
from diagrams.programming.language import Go
from diagrams.generic.device import Mobile

with Diagram("DORA Metrics Repository - Architecture", direction="LR", filename="dora_architecture", show=False):

    # External Data Sources
    gitlab_ci = GitlabCI("GitLab CI/CD")
    gitlab_vcs = Gitlab("GitLab (VCS)")
    prometheus = Prometheus("Prometheus")
    mongodb = Mongodb("MongoDB")

    # External Connector Adapters
    gitlab_connector = Blank("GitLab Connector\n(internal/connectors/gitlab)")
    prometheus_connector = Blank("Prometheus Connector\n(internal/connectors/prometheus)")

    # Database Service
    mongo_db = Blank("MongoDB Service\n(internal/database/mongodb)")

    # Ingestion & Aggregation Services
    ingest = Blank("Ingestion Service\n(internal/services/ingest)")
    trigger = Blank("Trigger Service\n(internal/services/trigger)")
    aggregate = Blank("Aggregation Service\n(internal/services/aggregate)")

    # Metric Services
    deployment_freq = Blank("Deployment Frequency\n(metrics/deployment_frequency.go)")
    lead_time = Blank("Lead Time for Changes\n(metrics/lead_time_for_changes.go)")
    cfr = Blank("Change Failure Rate\n(metrics/change_failure_rate.go)")
    mttr = Blank("Mean Time to Restore\n(metrics/mean_time_to_restore.go)")

    # Data Access Layer
    daos = Blank("Data Access Layer\n(internal/daos) - 28 repository-pattern modules")

    # API Layer
    api_router = Blank("API Layer\n(internal/api + router.go)")
    handlers = Blank("API Handlers\n(internal/api/handler)")

    # Models / Utilities
    models = Blank("Domain Models\n(internal/models)")
    times_util = Blank("Utility: times\n(date normalization)")
    numeric_util = Blank("Utility: numeric\n(rounding helpers)")

    # Deployment
    docker = Docker("Docker (multi-stage)")
    helm = Helm("Helm Chart (K8s)")

    # Observability
    prom_http = Blank("HTTP Metrics Middleware\n(internal/metrics)")

    # External integrations
    github = Blank("GitHub")
    github_actions = Blank("GitHub Actions")

    # Layer connectors
    api_router --> gitlab_connector
    api_router --> prometheus_connector

    # Two-phase pipeline
    gitlab_ci --> gitlab_connector
    gitlab_vcs --> gitlab_connector
    prometheus --> prometheus_connector
    trigger << Edge(label="Phase 1: ingest.All()", color="blue", style="dashed")
    trigger >> Edge(label="Phase 2: aggregate.All()", color="green", style="dashed")
    gitlab_connector --> ingest
    prometheus_connector --> ingest
    ingest --> trigger
    trigger --> aggregate
    aggregate --> daos
    daos --> mongo_db
    mongo_db --> mongodb

    # Metric services consume aggregates
    daos --> deployment_freq
    daos --> lead_time
    daos --> cfr
    daos --> mttr
    aggregate --> deployment_freq
    aggregate --> lead_time
    aggregate --> cfr
    aggregate --> mttr

    # API handlers dependencies
    handlers --> daos
    handlers --> models
    handlers --> times_util
    handlers --> numeric_util
    handlers --> prom_http
    api_router --> handlers
    api_router --> times_util
    api_router --> numeric_util

    # Models & utilities
    daos --> models
    models --> times_util
    models --> numeric_util

    # Deployment
    docker --> helm
    docker --> api_router
    helm --> docker

    # Observability & external integrations
    prom_http --> prometheus
    github --> gitlab_vcs
    github_actions --> github
    gitlab_ci --> github_actions

    # GitHub integration via API layer
    github_connector = Blank("GitHub Connector\n(internal/connectors/github)")
    api_router --> github_connector
    github_connector --> github

    # Technology annotations
    api_router.note = Go
    handlers.note = Go

    # Legend
    legend = Blank("Legend: blue=dashed=Phase 1, green=dashed=Phase 2")
    legend2 = Blank("Architecture: layered, clean architecture, two-phase ingestion pipeline")
    legend3 = Mobile("Go-based backend service")
    legend3.note = Go

    output = "DORA Metrics Repository - Architecture"
    print(output)