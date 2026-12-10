If you are using the `diagrams` library, the new documentation shows the import style is `from diagrams.<category>.<subcategory> import <ClassName>`. I'll use that style for this repository's architecture components.

```python
from diagrams import Diagram, Edge
from diagrams.generic.blank import Blank
from diagrams.k8s.compute import Deployment
from diagrams.onprem.ci import GitlabCI
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.database import Mongodb
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.network import Nginx
from diagrams.onprem.container import Docker
from diagrams.onprem.iac import Helm
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.vcs import Github
from diagrams.onprem.network import Traefik
from diagrams.onprem.network import Kong
from diagrams.programming.framework import Gin
from diagrams.programming.language import Go
from diagrams.programming.language import Python
from diagrams.onprem.groupware import Nextcloud
from diagrams.onprem.network import Nginx as Nginx2

with Diagram("DORA Metrics Repository - Architecture", direction="LR", show=False):

    # External Systems / Data Sources
    gitlab = GitlabCI("GitLab CI/CD")
    gitlabvcs = Gitlab("GitLab (VCS)")
    prometheus = Prometheus("Prometheus")
    mongodb = Mongodb("MongoDB")
    nginx = Nginx("Nginx (Ingress)")

    # External Connector Adapters
    gitlab_connector = Blank("GitLab Connector\n(internal/connectors/gitlab)")
    prometheus_connector = Blank("Prometheus Connector\n(internal/connectors/prometheus)")

    # Database Service
    mongo_db = Blank("MongoDB Service\n(internal/database/mongodb)")

    # Ingestion Services
    ingest = Blank("Ingestion Service\n(internal/services/ingest)")
    trigger = Blank("Trigger Service\n(internal/services/trigger)")
    aggregate = Blank("Aggregation Service\n(internal/services/aggregate)")

    # Metric Services
    deployment_freq = Blank("Deployment Frequency\n(internal/services/metrics/deployment_frequency.go)")
    lead_time = Blank("Lead Time for Changes\n(internal/services/metrics/lead_time_for_changes.go)")
    cfr = Blank("Change Failure Rate\n(internal/services/metrics/change_failure_rate.go)")
    mttr = Blank("Mean Time to Restore\n(internal/services/metrics/mean_time_to_restore.go)")

    # Data Access Layer (DAOs)
    daos = Blank("Data Access Layer\n(internal/daos) - 28 repository-pattern CRUD modules")

    # API Layer
    gin = Gin("Gin HTTP Framework")
    api = Blank("API Layer\n(internal/api + router.go)")
    handlers = Blank("API Handlers\n(internal/api/handler)")

    # Models / Utilities
    models = Blank("Domain Models\n(internal/models)")
    times = Blank("Utility: times\n(date normalization)")
    numeric = Blank("Utility: numeric\n(rounding helpers)")

    # Deployment
    docker = Docker("Docker (multi-stage)")
    helm = Helm("Helm Chart (K8s)")

    # External VCS / CI Integrations
    github = Github("GitHub")
    actions = GithubActions("GitHub Actions")

    # Observability
    prom_http = Blank("Prometheus HTTP Metrics\n(internal/metrics middleware)")

    # Connect the layers
    nginx --> gitlab
    gitlab --> gitlab_connector
    prometheus --> prometheus_connector
    prometheus_connector --> ingest
    gitlab_connector --> ingest
    ingest --> trigger
    trigger --> aggregate
    aggregate --> daos
    daos --> mongo_db
    mongo_db --> mongodb
    api --> gin
    gin --> handlers
    handlers --> daos
    handlers --> gitlab_connector
    handlers --> prometheus_connector
    ingest --> models
    aggregate --> models
    daos --> models
    daos --> times
    daos --> numeric
    api --> times
    api --> numeric
    api --> prom_http
    api --> docker

    # Deployment orchestration
    docker --> helm
    docker --> nginx
    github --> gitlab
    actions --> github

    # Show the two-phase pipeline annotation
    trigger << Edge(label="Phase 1: ingest.All()", color="blue", style="dashed")
    aggregate << Edge(label="Phase 2: aggregate.All()", color="green", style="dashed")
```