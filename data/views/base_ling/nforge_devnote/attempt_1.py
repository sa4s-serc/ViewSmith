```python
from diagrams import Diagram, Cluster, Component, Connection, Annotation
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.ml import DeepLearningAmis, DeepLearningContainers, Deepcomposer, Deeplens, Deepracer
from diagrams.aws.compute import ElasticBeanstalk, ElasticContainerService, ElasticContainerServiceContainer, ElasticContainerServiceService, ElasticComputeService, ElasticHighPerformanceComputing
from diagrams.aws.network import CloudFront, CloudFrontEdgeLocation, CloudFrontStreamingDistribution, CloudFrontDownloadDistribution, CloudFrontDownloadDistribution
from diagrams.aws.storage import EBS, EFS, FSx
from diagrams.aws.management import ElasticSearch, Elasticsearch, Elasticache, ElastiCacheCacheNode, ElastiCacheForMemcached, ElastiCacheForRedis, ElastiCacheForRedis
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS, DynamoDB, DynamoDBStreams, RDSInstance, RDSMariadbInstance, RDSMysqlInstance, RDSPostgresqlInstance, RDSOracleInstance, RDSOnVmware, RDSSqlServerInstance, RDSInstance
from diagrams.aws.ml import SageMaker, AIHub, AutoML
from diagrams.aws.integration import SNS, SQS, API, APIConnections, EventBridge, EventBridgeCustomEventBusResource, EventBridgeDefaultEventBusResource, EventBridgeSaasPartnerEventBusResource, MQ
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm, CloudWatchLogs, CloudWatchEventEventBased, CloudWatchEventTimeBased, CloudWatchRule, CloudWatchEvent
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose, KinesisDataStreams, KinesisVideoStreams, Redshift
from diagrams.aws.devtools import CLI, Codebuild, Codecommit, CodePipeline, Codestar, CodeDeploy, CodeArtifact, CodePipeline, CodeBuild, CodeCommit
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, ALB, EKS, EC2Instance, EC2InstancePool, ECR, ECS, LambdaFunction, Fargate
from diagrams.aws.storage import S3, EFS, EBS, FSx
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, NLB, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, IAMRole, IAMPolicy, KMS, SecretsManager, CloudHSM, GuardDuty, WAF, WAFFilteringRule
from diagrams.aws.database import Aurora, RDS