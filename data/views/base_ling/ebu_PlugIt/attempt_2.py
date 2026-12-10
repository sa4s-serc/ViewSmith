```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2, ELB, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCSubnet
from diagrams.aws.database import RDS, DynamoDB
from diagrams.aws.security import IAM, KMS, Shield, WAF
from diagrams.aws.storage import S3, EFS
from diagrams.aws.ml import SageMaker
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.generic.os import Linux
from diagrams.programming.framework import Django
from diagrams.k8s.controlplane import K8S
from diagrams.openstack.compute import Nova
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import CLI
from diagrams.aws.enduser import Workdocs
from diagrams.aws.business import BusinessApplications
from diagrams.azure.compute import VM
from diagrams.aws.network import NetworkFirewall
from diagrams.aws.security import CertificateManager
from diagrams.aws.database import Aurora
from diagrams.aws.compute import ECS
from diagrams.aws.ml import Rekognition
from diagrams.aws.storage import EBS
from diagrams.aws.satellite import GroundStation
from diagrams.aws.management import Organizations
from diagrams.aws.monitoring import Prometheus as PrometheusMon
from diagrams.azure.database import CosmosDB
from diagrams.aws.ml import AutoML
from diagrams.aws.network import LoadBalancer
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.database import RDS
from diagrams.aws.storage import EFS
from diagrams.aws.compute import EC2
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM, KMS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS
from diagrams.aws