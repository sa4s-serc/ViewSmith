from diagrams import Diagram, Cluster
from diagrams.aws.ml import SageMaker, SageMakerModel
from diagrams.aws.storage import S3, DynamoDB
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import Lambda, EC2, ContainerRegistry
from diagrams.aws.network import APIGateway, ELB, VPC
from diagrams.aws.security import IAM, KMS, LakeFormation
from diagrams.onprem.ml import MLflow
from diagrams.programming.language import Python
from diagrams.generic.os import Linux
from diagrams.azure.iot import IoTHub
# Note: Using generic nodes for Hugging Face and Gradio as they are not in the provided AWS-specific import list
from diagrams import Node, Edge

with Diagram("Amazon SageMaker MLOps Architecture", show_signature=False, direction="TB"):
    
    # External Users and Inputs
    with Cluster("Users & Clients"):
        DataScientists = Node("Data Scientists", shape="Cylinder")
        EndUsers = Node("End Users", shape="Cylinder")
        DevOps = Node("DevOps", shape="Cylinder")
    
    # Infrastructure Layer (VPC & Network)
    with Cluster("Infrastructure & Security"):
        VPC = Node("VPC", shape="Cylinder", color="lightblue")
        PrivateSubnet = Node("Private Subnet", shape="Cylinder", color="lightblue")
        PublicSubnet = Node("Public Subnet", shape="Cylinder", color="lightblue")
        IAM = Node("IAM & RBAC", shape="Cylinder", color="lightcoral")
        KMS = Node("KMS Encryption", shape="Cylinder", color="lightcoral")
        LakeFormation = Node("Lake Formation", shape="Cylinder", color="lightcoral")
        APIGateway = Node("API Gateway", shape="Cylinder", color="lightblue")
        ELB = Node("ELB (Application)", shape="Cylinder", color="lightblue")

    # Data Layer (Feature Store)
    with Cluster("Data Engineering & Feature Store"):
        S3_Offline = Node("S3 (Offline Store)", shape="Cylinder", color="lightgreen")
        DynamoDB_Online = Node("DynamoDB (Online Store)", shape="Cylinder", color="lightgreen")
        Lambda_Ingest = Node("Lambda (Ingestion)", shape="Cylinder", color="lightyellow")
        Glue_ETL = Node("Glue (ETL)", shape="Cylinder", color="lightyellow")
        RawData = Node("Raw Data Ingestion", shape="Cylinder")

    # Training & Orchestration Layer
    with Cluster("Model Training & Orchestration"):
        SageMakerTraining = Node("SageMaker Training", shape="Cylinder", color="lightblue")
        SageMakerNotebook = Node("SageMaker Notebook", shape="Cylinder", color="lightblue")
        MLflow_Track = Node("MLflow Tracking", shape="Cylinder", color="lightblue")
        SageMakerPipeline = Node("SageMaker Pipelines", shape="Cylinder", color="lightblue")
        HuggingFaceModels = Node("Hugging Face Models", shape="Cylinder", color="orange")
        BYOC_Container = Node("BYOC Container", shape="Cylinder", color="orange")
        Diffusion = Node("Diffusers (GenAI)", shape="Cylinder", color="orange")

    # Serving & Deployment Layer
    with Cluster("Serving & Deployment"):
        SageMakerEndpoint = Node("SageMaker Endpoint", shape="Cylinder", color="lightblue")
        CanaryDeployment = Node("Canary Deployment", shape="Cylinder", color="lightcoral")
        AutoScaling = Node("Auto Scaling", shape="Cylinder", color="lightcoral")
        GradioInterface = Node("Gradio Interface", shape="Cylinder", color="orange")

    # Monitoring & Governance Layer
    with Cluster("Monitoring & Governance"):
        SageMakerMonitor = Node("SageMaker Model Monitor", shape="Cylinder", color="lightcoral")
        SageMakerClarify = Node("SageMaker Clarify", shape="Cylinder", color="lightcoral")
        SageMakerExplainability = Node("SHAP/XAI", shape="Cylinder", color="lightcoral")
        CloudWatch = Node("CloudWatch Logs", shape="Cylinder", color="lightcoral")
        SageMakerAccount = Node("SageMaker Account", shape="Cylinder", color="lightcoral")

    # Connections
    
    # User Interactions
    DataScientists >> SageMakerNotebook
    EndUsers >> GradioInterface
    EndUsers >> SageMakerEndpoint
    
    # Data Flow
    RawData >> Lambda_Ingest
    Lambda_Ingest >> S3_Offline
    S3_Offline >> Glue_ETL
    Glue_ETL >> S3_Offline
    S3_Offline >> SageMakerTraining
    DynamoDB_Online >> SageMakerEndpoint
    
    # Feature Store Separation
    S3_Offline &<-- "Offline" --> SageMakerTraining
    DynamoDB_Online &<-- "Online" --> SageMakerEndpoint
    
    # Training & Hugging Face
    SageMakerTraining >> HuggingFaceModels
    HuggingFaceModels == "PyTorch/TF"
    Diffusion >> GradioInterface
    BYOC_Container >> SageMakerTraining
    SageMakerNotebook <--> SageMakerPipeline
    SageMakerPipeline >> SageMakerTraining
    
    # Serving & Guardrails
    SageMakerEndpoint << CanaryDeployment
    CanaryDeployment << AutoScaling
    APIGateway >> SageMakerEndpoint
    ELB >> SageMakerEndpoint
    
    # Monitoring & Governance
    SageMakerTraining >> SageMakerMonitor
    SageMakerTraining >> SageMakerClarify
    SageMakerTraining >> SageMakerExplainability
    SageMakerEndpoint >> SageMakerMonitor
    SageMakerMonitor >> CloudWatch
    SageMakerClarify >> CloudWatch
    SageMakerAccount >> IAM
    IAM >> SageMakerTraining
    IAM >> SageMakerEndpoint
    KMS >> S3_Offline
    KMS >> DynamoDB_Online
    LakeFormation >> S3_Offline
    LakeFormation >> DynamoDB_Online

    # Styling
    DataScientists & EndUsers & DevOps == "white"
    VPC & PrivateSubnet & PublicSubnet & APIGateway & ELB == "blue"
    S3_Offline & DynamoDB_Online == "green"
    Lambda_Ingest & Glue_ETL == "yellow"
    SageMakerTraining & SageMakerNotebook & SageMakerPipeline & MLflow_Track & SageMakerEndpoint & CanaryDeployment & AutoScaling == "blue"
    HuggingFaceModels & BYOC_Container & Diffusion & GradioInterface == "orange"
    SageMakerMonitor & SageMakerClarify & SageMakerExplainability & CloudWatch & SageMakerAccount & IAM & KMS & LakeFormation == "red"
    
    # Labels
    SageMakerTraining.label("Training Jobs")
    SageMakerNotebook.label("Notebooks")
    SageMakerEndpoint.label("Endpoints")
    SageMakerPipeline.label("Orchestration")
    S3_Offline.label("Offline Store")
    DynamoDB_Online.label("Online Store")
    Lambda_Ingest.label("Event-Driven")