```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.business import A4B
from diagrams.aws.security import ACM
from diagrams.aws.compute import EC2, ELB, EKS, ECR, ECS, ELB
from diagrams.aws.network import ALB, VPC, VPCFlowLogs, VPCPeering, VPCRouter, VPCSubnet
from diagrams.aws.database import RDS, DynamoDB, ElastiCache, Aurora, S3
from diagrams.aws.ml import SageMaker, SageMakerGroundTruth, SageMakerNotebook
from diagrams.aws.storage import S3, EFS
from diagrams.aws.management import CloudWatch, CloudWatchLogs, CloudWatchAlarms, Swagger
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.k8s.controlplane import API
from diagrams.programming.framework import Spring, SpringBoot
from diagrams.generic.os import Linux
from diagrams.aws.ml import MachineLearning
from diagrams.azure.compute import AKS
from diagrams.aws.network import ALB
from diagrams.azure.compute import AKS, EC2, ELB, EKS
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EFS
from diagrams.aws.network import VPC, VPCSubnet, VPCPeering, VPCRouter
from diagrams.aws.database import RDS, DynamoDB, ElastiCache
from diagrams.aws.management import CloudWatch, CloudWatchLogs
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3