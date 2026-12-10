from diagrams import Diagram, Component, Node, Annotation, Group, Edge
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway, VPCeNetInterface, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws.security import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws.ml import Sagemaker, SageMakerNotebook, SagemakerTrainingJob, SageMakerModel, SagemakerEndpoint
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.database import RDS, DynamoDB, MongoDB, Postgres
from diagrams.aws.management import CloudWatchLogs, CloudWatchMetrics, CloudWatchAlarms, CloudWatchEvent
from diagrams.aws.ml import MachineLearning
from diagrams.aws.analytics import Redshift
from diagrams.aws.ml import DeepLearning
from diagrams.aws.compute import Lambda, ECS, ECR, ECSContainer
from diagrams.aws import S3, EFS, EBS, Lambda
from diagrams.aws import EC2, Lambda, S3, EFS, EBS
from diagrams.aws import ECS, ECR, Lambda, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS
from diagrams.aws import EC2, EC2Instance, EC2SpotInstance, EC2ContainerService, EC2ContainerServiceContainer, ELB, S3, EFS, EBS, IAM, KMS, SecretsManager, SNS, SQS, RDS, DynamoDB, MongoDB, Postgres, Prometheus, Grafana, CloudWatch, SageMaker, SageMakerNotebook, SageMakerTrainingJob, SageMakerModel, SageMakerEndpoint
from diagrams.aws import VPC, Subnet, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB
from diagrams.aws import IAM, IAMRole, IAMUser, KMS, SecretsManager
from diagrams.aws import Lambda, ECS, ECR, S3, EFS, EBS