```python
from diagrams.aws.general import Client
from diagrams.aws.compute import EC2
from diagrams.aws.network import ELB, VPC, VPCPeering
from diagrams.azure.compute import AKS, ContainerApps
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.database import CosmosDB
from diagrams.aws.security import IAM, KMS
from diagrams.aws.ml import SageMaker
from diagrams.aws.mobile import APIGateway
from diagrams.aws.storage import S3, EFS
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.migration import DataSync
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.k8s.controlplane import K8S, KProxy
from diagrams.k8s.compute import Deployment, ReplicaSet, DaemonSet
from diagrams.k8s.network import Ingress, Service
from diagrams.gcp.compute import GKE, GCE
from diagrams.azure.compute import ContainerInstances
from diagrams.aws.ml import SageMakerModel
from diagrams.aws.compute import Lambda
from diagrams.aws.migration import DataPipeline
from diagrams.azure.identity import ActiveDirectory, ManagedIdentities
from diagrams.azure.compute import ContainerApps, VM
from diagrams.aws.network import ALB, NLB
from diagrams.aws.compute import EC2Instances, EKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.aws.compute import ECS, ECR, EKS
from diagrams.aws.compute import ECS, ECR, EKS, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS, Lambda, ECS, ECR, Fargate
from diagrams.aws.compute import EC2, EC2Instances, EKS