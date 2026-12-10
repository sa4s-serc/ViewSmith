import diagrams

from diagrams import Diagram
from diagrams.aws.analytics import Athena, Glue, Redshift
from diagrams.aws.compute import Batch, Lambda, EC2
from diagrams.aws.ml import SagemakerModel, Sagemaker
from diagrams.aws.storage import S3
from diagrams.aws.network import ALB
from diagrams.aws.integration import Eventbridge, StepFunctions
from diagrams.aws.management import Cloudwatch, Cloudtrail
from diagrams.aws.security import IAM, KMS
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
    fs_fg = SagemakerModel("Feature Store Feature Groups")
    fs_online = SagemakerModel("Online Store")
    fs_offline = S3("Offline Store (S3 + Parquet)")
    athena = Athena("Athena (Offline Joins / Time-Travel)")

    # Hugging Face MLOps Track
    hf_pipeline = SagemakerModel("SageMaker Pipelines (Hugging Face)")
    hf_endpoint = SagemakerModel("Real-time Inference Endpoint")
    hf_batch = SagemakerModel("Batch Transform")
    hf_model_card = Github("HF Model Cards / Hub")

    # Monitoring & Governance Track
    monitor = SagemakerModel("Model Monitor / Clarify")
    drift = Cloudwatch("Drift Detection (CloudWatch)")
    mlflow = Mlflow("MLflow Tracking")
    neptune = Neptune("ML Lineage (Neptune)")
    airflow = Airflow("ML Lineage Pipeline (Airflow)")

    # Platform Samples
    platform_pipeline = SagemakerModel("Platform Pipelines")
    platform_inference = SagemakerModel("Multi-Model Endpoint / TorchServe")
    hpo = SagemakerModel("HPO (XGBoost)")

    # Supporting infrastructure
    lambda_ingest = Lambda("Ingestion Lambda")
    step_fn = StepFunctions("Pipeline Orchestration (Step Functions)")
    eventbridge = Eventbridge("EventBridge (S3 Triggers)")
    iam = IAM("IAM / Lake Formation Security")
    kms = KMS("KMS (Encryption)")

    # Connect Feature Store track
    notebook >> fs_fg
    fs_fg >> fs_online
    fs_fg >> fs_offline
    athena >> fs_offline
    fs_offline >> athena

    # Connect Hugging Face track
    notebook >> hf_pipeline
    hf_pipeline >> hf_endpoint
    hf_pipeline >> hf_batch
    hf_model_card >> hf_pipeline
    hf_model_card = Blank("Hub Auth / push")
    notebook >> hf_model_card

    # Connect Monitoring track
    hf_endpoint >> monitor
    monitor >> drift
    monitor >> mlflow
    mlflow >> neptune
    airflow >> neptune
    Github >> airflow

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
    kms >> fs_offline
    okta = Blank("Auth (Cognito / OKTA)")
    notebook >> okta

    # Observability
    monitor >> Splunk
    drift >> Splunk

    # Foundation
    data_sources = Blank("Data Sources (Athena / Faker / External)")
    notebook << data_sources

print("Diagram generated: immersion_day_labs_architecture.png")