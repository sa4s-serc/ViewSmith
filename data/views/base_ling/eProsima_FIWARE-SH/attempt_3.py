```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, ELB, EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import IAM, KMS, SecurityHub
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8sCluster, K8sPod, K8sService, K8sDeployment
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.generic.os import Linux
from diagrams.aws.ml import SageMaker
from diagrams.aws.migration import MigrationHub
from diagrams.aws.integration import SQS, SNS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import VPC, Subnet, VPCPeering
from diagrams.aws.compute import ECS
from diagrams.aws.storage import EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.integration import MQ, SQS
from diagrams.aws.compute import EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import