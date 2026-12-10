from diagrams import Diagram, Edge

from diagrams.onprem.mlops import Mlflow
from diagrams.onprem.mlops import Polyaxon
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.container import Docker
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import MongoDB
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.network import Bind9
from diagrams.onprem.container import Containerd
from diagrams.onprem.orchestration import Nomad
from diagrams.onprem.analytics import Powerbi
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.logging import Loki
from diagrams.onprem.messaging import RabbitMQ
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.groupware import Nextcloud
from diagrams.onprem.vcs import Github
from diagrams.onprem.vcs import Git
from diagrams.onprem.vcs import Gitlab
from diagrams.onprem.auth import Dex
from diagrams.onprem.certificates import LetsEncrypt
from diagrams.onprem.security import Trivy
from diagrams.onprem.network import Traefik
from diagrams.onprem.network import HAProxy
from diagrams.onprem.network import Envoy


with Diagram("xydo1990_mlops_zoomcamp_homework", filename="mlops_zoomcamp_homework.png", direction="LR"):

    training = Docker("Train Model (ResNet50/FastAI + MLflow autolog)")
    get_data = Docker("Get Data (Kaggle API)")
    registry = Mlflow("MLflow Model Registry")
    batch_prefect = Docker("Batch Inference (Prefect 2.0 flow)")
    batch_deployment = Docker("Prefect Deployment (IntervalSchedule)")
    streaming = Docker("Streaming Inference (Flask/Gunicorn)")
    streaming_client = Docker("Streaming Client (1 img/s)")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")
    makefile = Docker("Makefile (task runner)")
    ci = GithubActions("CI (.github/workflows/.ci-tests.yml)")

    get_data >> training
    training >> registry
    registry >> batch_prefect
    registry >> streaming
    batch_prefect >> batch_deployment
    batch_deployment >> monitoring
    batch_deployment << streaming
    streaming << streaming_client
    streaming >> MongoDB
    streaming >> monitoring
    monitoring >> Prometheus
    monitoring << Grafana
    docker_compose >> registry
    docker_compose >> nginx
    docker_compose >> MongoDB
    docker_compose >> monitoring
    docker_compose >> Prometheus
    docker_compose >> Grafana
    docker_compose >> batch_prefect
    docker_compose >> streaming
    makefile >> training
    makefile >> get_data
    makefile >> registry
    makefile >> batch_prefect
    makefile >> streaming
    makefile >> monitoring
    ci << Docker("Unit Tests (tests/unittests.py)")