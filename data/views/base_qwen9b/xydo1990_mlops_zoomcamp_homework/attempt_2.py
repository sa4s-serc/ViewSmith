from diagrams import Diagram, Cluster
from diagrams.onprem.container import Docker
from diagrams.onprem.web import Nginx
from diagrams.onprem.database import MongoDB, PostgreSQL
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.iac import DockerCompose
from diagrams.onprem.dev import Makefile
from diagrams.onprem.queue import RabbitMQ
from diagrams.generic.ml import Model
from diagrams.onprem.security import Firewall
from diagrams.generic.web import HttpAPI
from diagrams.generic.storage import Parquet
from diagrams.generic.file import CSV
from diagrams.onprem.analytics import Evidently
from diagrams.onprem.ci import Git
from diagrams.onprem.storage import S3
from diagrams.onprem.workflow import Cron
from diagrams.programming.language import Python
from diagrams.onprem.compute import EC2
from diagrams.onprem.compute import Lambda
from diagrams.onprem.compute import VM
from diagrams.onprem.network import VPC
from diagrams.onprem.iac import Terraform

with Diagram("MLOps Zoomcamp: Lego Minifigure Classification", show=False):
    with Cluster("Infrastructure & Orchestration"):
        make = Makefile()
        terraform = Terraform()
        docker_compose = DockerCompose()
        vpc = VPC()
        firewall = Firewall()
        docker_registry = Docker()
        train_env = VM().with_label("Training Env")
        prod_env = VM().with_label("Production Env")
        
        make >> terraform
        terraform >> docker_compose
        docker_compose >> vpc
        vpc >> firewall
        firewall >> train_env
        firewall >> prod_env
        train_env >> docker_registry
        prod_env >> docker_registry

    with Cluster("Data Preparation & Storage"):
        git = Git()
        csv_in = CSV().with_label("Input CSV")
        parquet_out = Parquet().with_label("Parquet Output")
        s3 = S3().with_label("Amazon S3")
        
        git >> csv_in
        csv_in >> parquet_out
        parquet_out >> s3
        s3 >> prod_env

    with Cluster("Model Training & Governance"):
        train_vm = VM().with_label("Training Node")
        model = Model("ResNet50")
        mlflow_server = VM().with_label("MLflow Registry")
        
        train_env >> train_vm
        train_vm >> model
        train_vm >> mlflow_server

    with Cluster("Inference Services"):
        batch_service = VM().with_label("Batch Prediction")
        stream_api = HttpAPI("/predict").with_label("Streaming API")
        mongo = MongoDB()
        
        prod_env >> batch_service
        prod_env >> stream_api
        batch_service >> mongo
        stream_api >> mongo

    with Cluster("Monitoring & Observability"):
        evidently = Evidently()
        prometheus = Prometheus()
        grafana = Grafana()
        
        evidently >> prometheus
        prometheus >> grafana
        batch_service >> evidently
        stream_api >> evidently

    with Cluster("Control Flow & Interactions"):
        # Batch Flow
        cron_batch = Cron("0 0 * * *").with_label("Prefect Scheduler")
        cron_batch >> batch_service
        batch_service >> parquet_out
        
        # Streaming Flow
        stream_client = HttpAPI("Client").with_label("Client")
        stream_client >> stream_api
        stream_api >> model
        
        # Training Flow
        model_client = HttpAPI("Training Script").with_label("Training Script")
        model_client >> mlflow_server

    # Styling and Connections
    style = {"fill": "#333333", "stroke": "#000000", "stroke_width": 2}
    
    # Connect components logically
    git >> csv_in
    csv_in >> parquet_out
    parquet_out >> s3
    
    train_vm >> model
    model >> mlflow_server
    
    prod_env >> batch_service
    prod_env >> stream_api
    
    batch_service >> parquet_out
    stream_api >> mongo
    batch_service >> mongo
    
    evidently >> prometheus
    prometheus >> grafana
    
    batch_service >> evidently
    stream_api >> evidently
    
    stream_client >> stream_api
    model_client >> mlflow_server

    style["color"] = "#333333"
    style["fill"] = "#ffffff"
    style["stroke"] = "#000000"
    style["stroke_width"] = 2

    # Render
    Diagram()