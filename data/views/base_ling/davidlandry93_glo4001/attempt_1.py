```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams.azure.compute import KubernetesServices, ContainerApps
from diagrams.aws.network import ALB, CLB
from diagrams.aws.ml import DeepLearning, SageMaker
from diagrams.aws.analytics import Kinesis
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import IAM
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2, ELB, EKS, EC2Instance, EC2SpotInstance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, Shield, KMS
from diagrams.aws.storage import S3, EFS
from diagrams.azure.compute import AKS, VM, VMScaleSet, ContainerApps
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE, GCE
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.programming.framework import Python, Django, Flask, NodeJS
from diagrams.azure.ml import MachineLearning
from diagrams.aws.satellite import Satellite
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.azure.database import CosmosDB, SQL
from diagrams.aws.database import DynamoDB, Aurora
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.azure.identity import ActiveDirectory
from diagrams.aws.compute import ECR, ECS
from diagrams