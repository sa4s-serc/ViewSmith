```python
from diagrams.aws.general import Client
from diagrams.aws.management import AWS
from diagrams.aws.database import Database
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, ELB, Route53, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, WAF, KMS, SecretsManager
from diagrams.aws.ml import SageMaker
from diagrams.aws.storage import S3, EBS, S3Glacier
from diagrams.aws.migration import DataSync
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.compute import Lambda, ECS
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import Shield, GuardDuty, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.management import CloudWatch, CloudTrail, Config
from diagrams.aws.devtools import Cloud9, CodeCommit, CodePipeline, CodeBuild
from diagrams.aws.security import IAM, KMS, SecretsManager, WAF
from diagrams.aws.network import ElasticLoadBalancing, VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.migration import DataSync, DataSyncAgent
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.analytics import Kinesis, Elasticsearch, KinesisDataAnalytics
from diagrams.aws.database import RDS, DynamoDB, Aurora, ElastiCache
from diagrams.aws.compute import EC2, ECS, Lambda, Fargate
from diagrams.aws.m