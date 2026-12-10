from diagrams import Diagram, Node, Edge, Group, Annotation
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, EC2ContainerRegistry
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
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