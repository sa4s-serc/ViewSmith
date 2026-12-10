import diagrams

from diagrams import Diagram
from diagrams.aws.analytics import Athena, Glue, GlueCrawlers, Redshift, SageMaker
from diagrams.aws.compute import Batch, Lambda, EC2
from diagrams.aws.ml import SagemakerModel
from diagrams.aws.storage import S3
from diagrams.aws.network import ALB
from diagrams.aws.integration import Eventbridge, StepFunctions
from diagrams.aws.management import Cloudwatch
from diagrams.aws.security import IAM
from diagrams.aws.analytics import LakeFormation
from diagrams.onprem.mlops import Mlflow
from diagrams.onprem.database import Neptune
from diagrams.onprem.analytics import Airflow
from diagrams.onprem.vcs import Github
from diagrams.saas.identity import Okta
from diagrams.onprem.logging import Splunk
from diagrams.generic.blank import Blank
from diagrams.aws.ml import Bedrock

with Diagram("SageMaker Immersion Day Labs Architecture", filename="immersion_day_labs_architecture", direction="LR"):
    notebook = Blank("Notebook / Workshop Modules")

    # Feature Store Track
    fs_fg = SageMaker("Feature Store Feature Groups")
    fs_online = SagemakerModel("Online Store")
    fs_offline = S3("Offline Store (S3 + Parquet)")

    # Hugging Face MLOps Track
    hf_pipeline = SageMaker("SageMaker Pipelines (Hugging Face)")
    hf_endpoint = SageMaker("Real-time Inference Endpoint")
    hf_batch = SageMaker("Batch Transform")
    hf_model_card = Github("HF Model Cards / Hub")

    # Monitoring & Governance Track
    monitor = SageMaker("Model Monitor / Clarify")
    drift = Cloudwatch("Drift Detection (CloudWatch)")
    mlflow = Mlflow("MLflow Tracking")
    neptune = Neptune("ML Lineage (Neptune)")
    airflow = Airflow("ML Lineage Pipeline (Airflow)")

    # Platform Samples
    platform_pipeline = SageMaker("Platform Pipelines")
    platform_inference = SageMaker("Multi-Model Endpoint / TorchServe")
    hpo = SageMaker("HPO (XGBoost)")

    # Supporting infrastructure
    lambda_ingest = Lambda("Ingestion Lambda")
    step_fn = StepFunctions("Pipeline Orchestration (Step Functions)")
    eventbridge = Eventbridge("EventBridge (S3 Triggers)")
    cloudwatch_mon = Cloudwatch("Scheduled Monitors")
    iam = IAM("IAM / Lake Formation Security")
    okta = Okta("Auth (Cognito / OKTA)")

    # Connect Feature Store track
    notebook >> fs_fg
    fs_fg >> fs_online
    fs_fg >> fs_offline
    fs_online << fs_offline  # online/offline consistency

    # Connect Hugging Face track
    notebook >> hf_pipeline
    hf_pipeline >> hf_endpoint
    hf_pipeline >> hf_batch
    hf_model_card >> pipeline_utils_placeholder = Blank("Hub Auth / push")

    # Connect Monitoring track
    hf_endpoint >> monitor
    monitor >> drift
    monitor >> mlflow
    mlflow >> neptune
    airflow >> neptune
    Github >> airflow  # lineage extraction

    # Connect Platform samples
    platform_pipeline >> platform_inference
    platform_pipeline >> hpo
    hpo >> platform_inference

    # Connect ingestion & orchestration
    S3 >> lambda_ingest
    lambda_ingest >> step_fn
    eventbridge >> lambda_ingest
    step_fn >> fs_fg

    # Security & governance
    iam >> fs_fg
    iam >> hf_pipeline
    okta >> mlflow

    # Observability
    monitor >> Splunk
    drift >> Splunk

    # Foundation
    notebook << Blank("Data Sources (Athena / Faker / External)")

print("Diagram generated: immersion_day_labs_architecture.png")