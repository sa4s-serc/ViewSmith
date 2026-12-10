```python
from diagrams import Diagram, Node, Component, Connection
from diagrams.aws.compute import EC2, ELB, EKS, ECR, IAM, CloudFront, ALB
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, Subnet, VCN
from diagrams.aws.security import KMS, SecretsManager, IAMRole, IAMPolicy
from diagrams.aws.storage import S3, EFS, EBS, EBSVolume
from diagrams.k8s.controlplane import K8S, K8SCluster, K8SService, K8SDeployment, K8SJob, K8SStatefulSet
from diagrams.k8s.compute import Deployment, StatefulSet, CronJob, DaemonSet
from diagrams.k8s.rbac import ClusterRole, ClusterRoleBinding, ServiceAccount
from diagrams.k8s.podconfig import ConfigMap, Secret
from diagrams.azure.compute import AKS, ContainerApps, ContainerRegistry
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.database import CosmosDB, Aurora, RDS
from diagrams.azure.integration import LogicApps, ServiceBus
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.on