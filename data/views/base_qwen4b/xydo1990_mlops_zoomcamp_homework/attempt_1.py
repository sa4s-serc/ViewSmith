from diagrams import Cloud, Server, Database
from diagrams.aws.general import Internet
from diagrams.onprem.network import Nginx
from diagrams.onprem.mlops import Mlflow
from diagrams.onprem.database import PostgreSQL, MongoDB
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
from diagrams.onprem.database import Minio

# Define the diagram
with Cloud("aws") as AF:
    # External/Cloud Infrastructure
    Internet << "Internet"
    IAM << "IAM"
    Terraform << "Terraform"
    
    # Core MLOps Orchestration & Tracking
    Terraform >> Prefect
    
    # Data Pipeline & Training
    Prefect >> Cassandra << "Batch Data Source"
    Cassandra >> Airflow << "Prefect Batch Flow"
    Airflow >> Celery << "Async Job Executor"
    Airflow >> PostgreSQL << "MLflow Metadata DB"
    Airflow >> Minio << "MLflow Artifacts (S3/Minio)"
    
    # MLflow Server
    Mlflow << "MLflow Server"
    Mlflow |--> PostgreSQL
    Mlflow |--> Minio
    
    # Prediction Services (Batch)
    Airflow >> Docker << "Batch Inference Container"
    Docker >> PostgreSQL
    
    # Prediction Services (Stream)
    Flask << "Flask Stream Service"
    Flask >> MongoDB << "MongoDB Logs"
    Flask >> Redis << "Cache"
    
    # Monitoring & Observability
    Prometheus << "Prometheus"
    Grafana << "Grafana"
    Grafana |--> Prometheus
    Grafana |--> MongoDB
    Grafana |--> Redis
    
    # Continuous Integration/Deployment
    Docker |--> AWS << "AWS Cloud"
    Docker |--> Terraform
    
    # Data Processing Layer (Adapter Pattern)
    PostgreSQL |--> Flask
    PostgreSQL |--> Docker