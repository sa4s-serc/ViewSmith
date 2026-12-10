from diagrams import Diagram, Node, Edge, Group, Component
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, EC2ContainerRegistry, ELB, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, ELBNetworkLoadBalancer, NLB
from diagrams.aws.security import IAM, IAMRole, IAMUser, KMS, SecretsManager, WAF
from diagrams.aws.ml import Sagemaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.database import RDS, DynamoDB, MongoDB, Postgres
from diagrams.aws.management import CloudWatchLogs, CloudWatchMetrics, CloudWatchAlarms, CloudWatchEvent
from diagrams.aws.ml import MachineLearning
from diagrams.aws.analytics import Redshift
from diagrams.aws import Lambda, ECS, ECR, EKS, EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint, VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.ml import MachineLearning
from diagrams.aws.analytics import Redshift
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.database import RDS, DynamoDB, MongoDB, Postgres
from diagrams.aws.management import CloudWatchLogs, CloudWatchMetrics, CloudWatchAlarms, CloudWatchEvent

with Diagram("MLOps Pipeline for Lego Minifigure Classification", show=False, direction="TB") as d:
    d.add(Node("Data Pipeline", categories="data", classes="data", show_legend=True))
    d.add(Node("Model Training", categories="ml", classes="ml", show_legend=True))
    d.add(Node("MLflow Registry", categories="ml", classes="ml", show_legend=True))
    d.add(Node("Batch Deployment", categories="deployment", classes="batch", show_legend=True))
    d.add(Node("Streaming Deployment", categories="deployment", classes="streaming", show_legend=True))
    d.add(Node("Monitoring", categories="monitoring", classes="evidently", show_legend=True))
    d.add(Node("Infrastructure", categories="infra", classes="docker", show_legend=True))

    d.add(Edge("Data Pipeline", "Model Training"))
    d.add(Edge("Model Training", "MLflow Registry"))
    d.add(Edge("MLflow Registry", "Batch Deployment"))
    d.add(Edge("MLflow Registry", "Streaming Deployment"))
    d.add(Edge("Batch Deployment", "Monitoring"))
    d.add(Edge("Streaming Deployment", "Monitoring"))
    d.add(Edge("Monitoring", "Infrastructure"))
    d.add(Edge("Data Pipeline", "Monitoring", style="dashed"))

    d.add(Node("Preprocessing", categories="data", classes="preprocess", show_legend=True))
    d.add(Node("Data Validation", categories="data", classes="validate", show_legend=True))
    d.add(Node("Training Loop", categories="ml", classes="train", show_legend=True))
    d.add(Node("Model Registry", categories="ml", classes="registry", show_legend=True))
    d.add(Node("Promotion to Production", categories="ml", classes="promote", show_legend=True))
    d.add(Node("Inference (Batch)", categories="inference", classes="batch", show_legend=True))
    d.add(Node("Inference (Streaming)", categories="inference", classes="streaming", show_legend=True))
    d.add(Node("Drift Detection", categories="monitoring", classes="evidently", show_legend=True))
    d.add(Node("Metrics Dashboard", categories="monitoring", classes="grafana", show_legend=True))

    d.add(Edge("Preprocessing", "Data Validation"))
    d.add(Edge("Data Validation", "Training Loop"))
    d.add(Edge("Training Loop", "Model Registry"))
    d.add(Edge("Model Registry", "Promotion to Production"))
    d.add(Edge("Promotion to Production", "Inference (Batch)"))
    d.add(Edge("Promotion to Production", "Inference (Streaming)"))
    d.add(Edge("Inference (Batch)", "Drift Detection"))
    d.add(Edge("Inference (Streaming)", "Drift Detection"))
    d.add(Edge("Drift Detection", "Metrics Dashboard"))
    d.add(Edge("Data Pipeline", "Preprocessing", style="dashed"))
    d.add(Edge("Preprocessing", "Inference (Batch)", style="dashed"))
    d.add(Edge("Preprocessing", "Inference (Streaming)", style="dashed"))