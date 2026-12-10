from diagrams import Cloud, Server, Database, Network, API, Container
from diagrams.onprem.network import Nginx
from diagrams.onprem.mlops import Mlflow
from diagrams.onprem.database import PostgreSQL, MongoDB, Minio
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.iac import Terraform
from diagrams.onprem.container import Docker
from diagrams.onprem.queue import Celery
from diagrams.onprem.mlops import Prefect
from diagrams.onprem.database import Cassandra
from diagrams.onprem.network import Redis
from diagrams.aws.security import IAM
from diagrams.onprem.workflow import Airflow
from diagrams.programming.framework import FastAPI, Flask
from diagrams.onprem.database import Evidently
from diagrams.onprem.network import Gunicorn

# Define the diagram
with Cloud("aws") as CloudStack:
    # Internet and Access Layer
    Internet << "Internet"
    Nginx << "Reverse Proxy (Nginx)"
    Nginx |--> IAM
    Nginx >> Flask
    Nginx >> Mlflow

    # Orchestration and CI/CD
    Terraform << "Terraform IaC"
    Terraform >> Prefect << "Prefect Orchestration"
    Prefect |--> Celery << "Async Batch Executor"
    Prefect |--> Docker << "Batch Service Container"
    Prefect |--> Docker << "Stream Service Container"

    # Data Sources and Processing
    Cassandra << "Batch Data Source (CSV/Parquet)"
    Cassandra >> Prefect
    Cassandra |--> Airflow << "Airflow Adapter Layer"
    Redis << "Redis Cache / Logs"

    # MLflow Tracking and Registry
    Mlflow << "MLflow Server"
    Mlflow |--> PostgreSQL << "MLflow Metadata DB"
    Mlflow |--> Minio << "MLflow Artifacts (S3/Minio)"

    # Prediction Services (Batch)
    Docker << "Batch Inference Container"
    Prefect >> Docker
    Docker |--> PostgreSQL << "Batch Results Storage"
    Docker |--> Evidently << "Batch Monitoring"

    # Prediction Services (Streaming)
    Flask << "Flask Stream Service"
    Flask >> MongoDB << "MongoDB Logs"
    Flask |--> Evidently << "Streaming Monitoring"

    # Monitoring and Observability
    Prometheus << "Prometheus Metrics"
    Grafana << "Grafana Dashboards"
    Grafana |--> Prometheus
    Grafana |--> MongoDB
    Grafana |--> Evidently
    Evidently << "Evidently AI (Drift Detection)"