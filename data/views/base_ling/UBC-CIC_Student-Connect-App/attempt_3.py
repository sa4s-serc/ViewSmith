```python
from diagrams import Diagram, Node, Edge, Cluster
from diagrams.aws.business import A4B
from diagrams.aws.security import ACM
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import Lambda, EC2, ELB
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, PublicSubnet, PrivateSubnet
from diagrams.aws.storage import S3, EFS, EBS, ELB
from diagrams.aws.integration import SNS, SQS, StepFunctions, AppSync
from diagrams.aws.ml import SageMaker
from diagrams.aws.monitoring import CloudWatch, XRay
from diagrams.aws.security import Cognito
from diagrams.gcp.ml import AIPlatform
from diagrams.k8s.controlplane import K8S
from diagrams.aws.compute import EKS
from diagrams.aws.network import ALB
from diagrams.aws.mobile import Amplify
from diagrams.aws.security import IAM
from diagrams.aws.management import CloudWatch, CloudTrail, CloudWatchAlarm
from diagrams.aws.analytics import ElasticsearchService
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import Route53, Route53HostedZone, RouteTable, NATGateway
from diagrams.aws.security import SecretsManager, KMS
from diagrams.aws.management import ParameterStore
from diagrams.aws.ml import Personalize
from diagrams.aws.database import DynamoDBStream
from diagrams.aws.compute import EC2Instance
from diagrams.aws.network import VPCGateway, InternetGateway, NATGateway, VPCPeering
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import EventBridge
from diagrams.aws.compute import ECS
from diagrams.aws.network import ELB
from diagrams.aws.compute import EKS
from diagrams.aws.compute import Lambda
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams.aws.database import DynamoDB, Elasticsearch, S3
from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.security import Cognito
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.management import CloudTrail
from diagrams.aws.security import IAM
from diagrams.aws.security import IAMRole
from diagrams.aws.integration import SNS, SQS, StepFunctions
from diagrams