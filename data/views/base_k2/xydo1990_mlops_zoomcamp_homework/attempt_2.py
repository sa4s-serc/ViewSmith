

from diagrams import Diagram, Edge

from diagrams.onprem.mlops import Mlflow
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.container import Docker
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import MongoDB
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.network import Bind9
from diagrams.onprem.container import Containerd
from diagrams.onprem.analytics import Powerbi
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.logging import Loki
from diagrams.onprem.network import Nginx as NginxProxy

with Diagram("xydo1990_mlops_zoomcamp_homework", filename="mlops_zoomcamp_homework.png", direction="LR"):

    training = Docker("Train Model (ResNet50/FastAI + MLflow autolog)")
    get_data = Docker("Get Data (Kaggle API)")
    registry = Mlflow("MLflow Model Registry")
    batch_prefect = Docker("Batch Inference (Prefect 2.0 flow)")
    batch_deployment = Docker("Prefect Deployment (IntervalSchedule)")
    streaming = Docker("Streaming Inference (Flask/Gunicorn)")
    streaming_client = Docker("Streaming Client (1 img/s)")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    grafana = Grafana("Grafana Dashboard")
    nginx = Nginx("Nginx (frontend proxy)")
    mongo = MongoDB("MongoDB")
    prometheus = Prometheus("Prometheus")
    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")
    makefile = Docker("Makefile (task runner)")
    ci = GithubActions("CI (.github/workflows/.ci-tests.yml)")
    unit_tests = Docker("Unit Tests (tests/unittests.py)")

    get_data >> training
    training >> registry
    registry >> batch_prefect
    registry >> streaming
    batch_prefect >> batch_deployment
    batch_deployment >> monitoring
    streaming << streaming_client
    streaming >> mongo
    streaming >> monitoring
    monitoring >> prometheus
    monitoring << grafana
    docker_compose >> registry
    docker_compose >> nginx
    docker_compose >> mongo
    docker_compose >> monitoring
    docker_compose >> prometheus
    docker_compose >> grafana
    docker_compose >> batch_prefect
    docker_compose >> streaming
    makefile >> training
    makefile >> get_data
    makefile >> registry
    makefile >> batch_prefect
    makefile >> streaming
    makefile >> monitoring
    ci << unit_tests

with Diagram("mlops_zoomcamp_homework_monitoring", filename="mlops_zoomcamp_homework_monitoring.png", direction="LR"):

    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    prometheus = Prometheus("Prometheus")
    grafana = Grafana("Grafana Dashboard")
    streaming = Docker("Streaming Inference (Flask/Gunicorn)")

    streaming >> monitoring
    monitoring >> prometheus
    monitoring << grafana

with Diagram("mlops_zoomcamp_homework_cicd", filename="mlops_zoomcamp_homework_cicd.png", direction="LR"):

    ci = GithubActions("CI (.github/workflows/.ci-tests.yml)")
    develop = Docker("develop branch (PR target)")
    makefile = Docker("Makefile (task runner)")
    unit_tests = Docker("Unit Tests (tests/unittests.py)")
    pylint = Docker("Pylint checks")

    ci >> develop
    makefile >> unit_tests
    makefile >> pylint
    ci << unit_tests

with Diagram("mlops_zoomcamp_homework_training", filename="mlops_zoomcamp_homework_training.png", direction="LR"):

    get_data = Docker("Get Data (Kaggle API)")
    training = Docker("Train Model (ResNet50/FastAI + MLflow autolog)")
    registry = Mlflow("MLflow Model Registry")
    notebook = Docker("Model Registry Promotion Notebook")
    makefile = Docker("Makefile (task runner)")

    get_data >> training
    training >> registry
    registry >> notebook
    makefile >> get_data
    makefile >> training
    makefile >> registry

with Diagram("mlops_zoomcamp_homework_infra", filename="mlops_zoomcamp_homework_infra.png", direction="LR"):

    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")
    nginx = Nginx("Nginx (frontend proxy)")
    mongo = MongoDB("MongoDB")
    prometheus = Prometheus("Prometheus")
    grafana = Grafana("Grafana Dashboard")
    minio = Docker("MinIO (S3-compatible object storage)")
    postgres = Docker("PostgreSQL (MLflow tracking backend)")

    docker_compose >> nginx
    docker_compose >> mongo
    docker_compose >> prometheus
    docker_compose >> grafana
    docker_compose >> minio
    docker_compose >> postgres
    nginx >> mongo
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    docker_compose >> monitoring
    monitoring >> prometheus
    monitoring << grafana

with Diagram("mlops_zoomcamp_homework_deploy", filename="mlops_zoomcamp_homework_deploy.png", direction="LR"):

    registry = Mlflow("MLflow Model Registry")
    batch_prefect = Docker("Batch Inference (Prefect 2.0 flow)")
    batch_deployment = Docker("Prefect Deployment (IntervalSchedule)")
    streaming = Docker("Streaming Inference (Flask/Gunicorn)")
    nginx = Nginx("Nginx (frontend proxy)")
    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    mongo = MongoDB("MongoDB")

    registry >> batch_prefect
    registry >> streaming
    batch_prefect >> batch_deployment
    batch_deployment >> monitoring
    streaming << nginx
    nginx >> monitoring
    docker_compose >> registry
    docker_compose >> batch_prefect
    docker_compose >> streaming
    docker_compose >> nginx
    docker_compose >> monitoring
    streaming >> mongo
    monitoring >> mongo

with Diagram("mlops_zoomcamp_homework_full", filename="mlops_zoomcamp_homework_full.png", direction="TB"):

    get_data = Docker("Get Data (Kaggle API)")
    training = Docker("Train Model (ResNet50/FastAI + MLflow autolog)")
    registry = Mlflow("MLflow Model Registry")
    notebook = Docker("Model Registry Promotion Notebook")
    batch_prefect = Docker("Batch Inference (Prefect 2.0 flow)")
    batch_deployment = Docker("Prefect Deployment (IntervalSchedule)")
    streaming = Docker("Streaming Inference (Flask/Gunicorn)")
    streaming_client = Docker("Streaming Client (1 img/s)")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    Grafana("Grafana Dashboard") >> monitoring
    prometheus = Prometheus("Prometheus")
    grafana = Grafana("Grafana Dashboard")
    nginx = Nginx("Nginx (frontend proxy)")
    mongo = MongoDB("MongoDB")
    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")
    makefile = Docker("Makefile (task runner)")
    ci = GithubActions("CI (.github/workflows/.ci-tests.yml)")
    unit_tests = Docker("Unit Tests (tests/unittests.py)")

    get_data >> training
    training >> registry
    registry >> batch_prefect
    registry >> streaming
    batch_prefect >> batch_deployment
    batch_deployment >> monitoring
    streaming << streaming_client
    streaming >> mongo
    streaming >> monitoring
    monitoring >> prometheus
    monitoring << grafana
    docker_compose >> registry
    docker_compose >> nginx
    docker_compose >> mongo
    docker_compose >> monitoring
    docker_compose >> prometheus
    docker_compose >> grafana
    docker_compose >> batch_prefect
    docker_compose >> streaming
    makefile >> training
    makefile >> get_data
    makefile >> registry
    makefile >> batch_prefect
    makefile >> streaming
    makefile >> monitoring
    ci << unit_tests
    registry >> notebook
    nginx >> monitoring
    nginx << streaming

with Diagram("mlops_zoomcamp_homework_deployment_batch", filename="mlops_zoomcamp_homework_deployment_batch.png", direction="LR"):

    registry = Mlflow("MLflow Model Registry")
    batch_prefect = Docker("Batch Inference (Prefect 2.0 flow)")
    batch_deployment = Docker("Prefect Deployment (IntervalSchedule)")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")

    registry >> batch_prefect
    batch_prefect >> batch_deployment
    batch_deployment >> monitoring
    docker_compose >> registry
    docker_compose >> batch_prefect
    docker_compose >> monitoring

with Diagram("mlops_zoomcamp_homework_deployment_streaming", filename="mlops_zoomcamp_homework_deployment_streaming.png", direction="LR"):

    registry = Mlflow("MLflow Model Registry")
    streaming = Docker("Streaming Inference (Flask/Gunicorn)")
    nginx = Nginx("Nginx (frontend proxy)")
    mongo = MongoDB("MongoDB")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    docker_compose = Docker("Docker Compose (mlflow, nginx, mongo, evidently, prometheus, grafana)")

    registry >> streaming
    streaming << nginx
    streaming >> mongo
    streaming >> monitoring
    docker_compose >> registry
    docker_compose >> streaming
    docker_compose >> nginx
    docker_compose >> mongo
    docker_compose >> monitoring

with Diagram("mlops_zoomcamp_homework_data", filename="mlops_zoomcamp_homework_data.png", direction="LR"):

    get_data = Docker("Get Data (Kaggle API)")
    training = Docker("Train Model (ResNet50/FastAI + MLflow autolog)")
    registry = Mlflow("MLflow Model Registry")
    makefile = Docker("Makefile (task runner)")

    get_data >> training
    training >> registry
    makefile >> get_data
    makefile >> training
    makefile >> registry

with Diagram("mlops_zoomcamp_homework_model_registry", filename="mlops_zoomcamp_homework_model_registry.png", direction="LR"):

    training = Docker("Train Model (ResNet50/FastAI + MLflow autolog)")
    registry = Mlflow("MLflow Model Registry")
    notebook = Docker("Model Registry Promotion Notebook")

    training >> registry
    registry >> notebook

with Diagram("mlops_zoomcamp_homework_monitoring_pipeline", filename="mlops_zoomcamp_homework_monitoring_pipeline.png", direction="LR"):

    streaming = Docker("Streaming Inference (Flask/Gunicorn)")
    mongo = MongoDB("MongoDB")
    monitoring = Docker("Evidently Monitoring (Flask + Prometheus)")
    prometheus = Prometheus("Prometheus")
    grafana = Grafana("Grafana Dashboard")
    nginx = Nginx("Nginx (frontend proxy)")

    streaming >> mongo
    streaming >> monitoring
    monitoring >> prometheus
    monitoring << grafana
    nginx >> monitoring
    nginx << streaming