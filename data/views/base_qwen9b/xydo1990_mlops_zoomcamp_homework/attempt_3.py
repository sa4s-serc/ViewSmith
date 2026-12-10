from diagrams import Diagram, Cluster
from diagrams.onprem.container import Docker
from diagrams.onprem.web import Nginx
from diagrams.onprem.database import MongoDB
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.iac import DockerCompose
from diagrams.onprem.dev import Prefect
from diagrams.onprem.queue import Kafka
from diagrams.generic.ml import Model
from diagrams.generic.file import CSV, Parquet
from diagrams.onprem.analytics import Evidently
from diagrams.onprem.ci import Git
from diagrams.onprem.storage import S3
from diagrams.generic.web import HTTP
from diagrams.programming.language import Python
from diagrams.onprem.compute import VM
from diagrams.onprem.network import Internet

with Diagram("MLOps Zoomcamp: Lego Minifigure Classification", show=False, direction="TB"):
    
    # --- External & Infrastructure Layer ---
    with Cluster("Infrastructure & Orchestration"):
        internet = Internet()
        git_repo = Git()
        docker_compose = DockerCompose()
        nginx = Nginx()
        
        internet >> nginx
        nginx >> HTTP("Client")
        git_repo >> Prefect("Prefect Flow")
        docker_compose >> Docker("Production Containers")
        Prefect("Prefect Flow") >> Docker("Batch Job Container")
        Prefect("Prefect Flow") >> Python("Training Script")
        Docker("Production Containers") >> Nginx()

    # --- Data Layer ---
    with Cluster("Data Storage"):
        csv_input = CSV("Input Logs").with_label("CSV Input")
        parquet_output = Parquet("Results").with_label("Parquet Output")
        s3_storage = S3("Amazon S3")
        mongo_db = MongoDB("MongoDB")
        
        Docker("Batch Job Container") >> parquet_output
        parquet_output >> s3_storage
        Docker("Streaming API") >> mongo_db
        mongo_db >> Evidently("Drift Detection")

    # --- ML Lifecycle Layer ---
    with Cluster("Model Training & Registry"):
        training_vm = VM("Training Node")
        resnet_model = Model("ResNet50 CNN")
        mlflow_server = VM("MLflow Registry")
        
        Python("Training Script") >> training_vm
        training_vm >> resnet_model
        training_vm >> mlflow_server
        resnet_model >> mlflow_server
        mlflow_server >> HTTP("Inference Service")

    # --- Inference Services ---
    with Cluster("Inference Services"):
        batch_service = Docker("Batch Prediction Job")
        stream_api = Docker("Streaming API (Flask)")
        
        Nginx() >> HTTP("Client")
        HTTP("Client") >> stream_api
        stream_api >> resnet_model
        stream_api >> mongo_db
        
        Prefect("Prefect Flow") >> batch_service
        batch_service >> resnet_model
        batch_service >> parquet_output

    # --- Observability Layer ---
    with Cluster("Monitoring & Observability"):
        evidently_service = VM("Evidently Service")
        prometheus = Prometheus()
        grafana = Grafana()
        
        stream_api >> evidently_service
        evidently_service >> prometheus
        prometheus >> Grafana("Grafana Dashboards")
        batch_service >> evidently_service

# Styling
style = {"fill": "white", "stroke": "black", "stroke_width": 1, "color": "black"}
with Diagram("MLOps Zoomcamp: Lego Minifigure Classification", show=False, direction="TB"):
    # Re-create diagram with correct imports and structure
    with Cluster("Infrastructure"):
        internet = Internet()
        git = Git()
        docker_compose = DockerCompose()
        nginx = Nginx()
        prefect = Prefect("Prefect Orchestrator")
        
        internet >> nginx
        git >> prefect
        docker_compose >> Docker("Container Registry")
        prefect >> Docker("Batch Runner")
        prefect >> Python("Training Pipeline")
        Docker("Container Registry") >> Nginx()
        Nginx() >> HTTP("Client")

    with Cluster("Data & Storage"):
        csv = CSV("Input Data")
        parquet = Parquet("Parquet Output")
        s3 = S3("Amazon S3")
        mongo = MongoDB("Inference Logs")
        
        Docker("Batch Runner") >> parquet
        parquet >> s3
        Docker("Streaming API") >> mongo

    with Cluster("ML Ops"):
        training = Python("Training Script")
        model = Model("ResNet50")
        mlflow = VM("MLflow Registry")
        
        training >> model
        training >> mlflow
        Docker("Streaming API") >> model
        model >> mlflow

    with Cluster("Inference"):
        batch = Docker("Batch Prediction")
        stream = Docker("Streaming API")
        
        nginx >> HTTP("Client")
        HTTP("Client") >> stream
        stream >> model
        stream >> mongo
        
        prefect >> batch
        batch >> model
        batch >> parquet

    with Cluster("Observability"):
        evidently = VM("Evidently Monitoring")
        prometheus = Prometheus()
        grafana = Grafana()
        
        stream >> evidently
        batch >> evidently
        evidently >> prometheus
        prometheus >> Grafana()

    # Connections
    Docker("Container Registry") >> Nginx()
    Nginx() >> HTTP("Client")
    HTTP("Client") >> Docker("Streaming API")
    Docker("Streaming API") >> Model("ResNet50")
    Model("ResNet50") >> VM("MLflow Registry")
    Docker("Batch Runner") >> Model("ResNet50")
    Model("ResNet50") >> VM("MLflow Registry")
    Docker("Batch Runner") >> Parquet("Parquet Output")
    Parquet("Parquet Output") >> S3("Amazon S3")
    Docker("Streaming API") >> MongoDB("Inference Logs")
    Docker("Batch Runner") >> VM("Evidently Monitoring")
    Docker("Streaming API") >> VM("Evidently Monitoring")
    VM("Evidently Monitoring") >> Prometheus()
    Prometheus() >> Grafana()
    Python("Training Pipeline") >> Model("ResNet50")
    Python("Training Pipeline") >> VM("MLflow Registry")