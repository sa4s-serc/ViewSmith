from diagrams import Diagram, Cluster
from diagrams.aws.storage import S3, DynamoDB
from diagrams.aws.compute import Lambda, Container
from diagrams.aws.network import APIGateway, ELB
from diagrams.aws.security import IAM
from diagrams.aws.ml import SageMaker
from diagrams.onprem.ml import MLflow
from diagrams.programming.language import Python
from diagrams.generic.os import Linux
from diagrams.aws.database import RDS
from diagrams.aws.management import CloudWatch
from diagrams.aws.network import VPC, Subnet
from diagrams.aws.ml import SageMakerPipeline

with Diagram("Amazon SageMaker MLOps Architecture", show_signature=False, direction="TB"):
    
    # User Layer
    with Cluster("Users & Clients"):
        DataScientists = Node("Data Scientists")
        EndUsers = Node("End Users / Clients")
        DevOpsEng = Node("DevOps Engineers")

    # Infrastructure Layer
    with Cluster("Infrastructure & Security"):
        VPC = Node("VPC")
        PrivateSubnet = Node("Private Subnet")
        PublicSubnet = Node("Public Subnet")
        IAM = Node("IAM & RBAC")
        KMS = Node("KMS Encryption")
        LakeFormation = Node("Lake Formation")
        APIGateway = Node("API Gateway")
        ELB = Node("Application Load Balancer")
        RDS = Node("RDS (Metadata)")

    # Data Engineering Layer
    with Cluster("Data Engineering & Feature Store"):
        S3_Offline = Node("S3 (Offline Store)")
        DynamoDB_Online = Node("DynamoDB (Online Store)")
        Lambda_Ingest = Node("Lambda (Ingestion)")
        Glue_ETL = Node("Glue (ETL)")
        RawData = Node("Raw Data Sources")

    # Training & Model Layer
    with Cluster("Model Training & Orchestration"):
        SageMakerTraining = Node("SageMaker Training Jobs")
        SageMakerNotebook = Node("SageMaker Notebooks")
        MLflow_Track = Node("MLflow Tracking")
        SageMakerPipeline = Node("SageMaker Pipelines")
        HuggingFaceModels = Node("Hugging Face Models")
        BYOC_Container = Node("BYOC Container")
        Diffusion = Node("Diffusers (GenAI)")

    # Serving Layer
    with Cluster("Serving & Deployment"):
        SageMakerEndpoint = Node("SageMaker Endpoint")
        CanaryDeployment = Node("Canary Deployment")
        AutoScaling = Node("Auto Scaling")
        GradioInterface = Node("Gradio Interface")

    # Observability Layer
    with Cluster("Monitoring & Governance"):
        SageMakerMonitor = Node("SageMaker Model Monitor")
        SageMakerClarify = Node("SageMaker Clarify")
        SageMakerExplainability = Node("SHAP/XAI")
        CloudWatch = Node("CloudWatch Logs")
        SageMakerAccount = Node("SageMaker Account Config")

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
    SageMakerTraining >> S3_Offline
    SageMakerTraining << "Offline"
    SageMakerEndpoint >> DynamoDB_Online
    SageMakerEndpoint << "Online"
    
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
    DataScientists & EndUsers & DevOpsEng == "white"
    VPC & PrivateSubnet & PublicSubnet & APIGateway & ELB & RDS == "blue"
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