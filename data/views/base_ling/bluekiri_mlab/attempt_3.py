```python
from diagrams import Diagram, Component, Node, Group, Mesh
from diagrams.aws.compute import EC2, ELB, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, ALB
from diagrams.aws.database import MongoDB, DynamoDB, Aurora, RDS
from diagrams.aws.security import IAM, KMS, WAF, Shield, ShieldAdvanced
from diagrams.aws.ml import Sagemaker, DeepLearningAmis, Personalize, Polly, Lex, Deepcomposer, Deepracer, DeepLearningContainers
from diagrams.aws.mobile import APIGateway, APIGatewayEndpoint
from diagrams.azure.compute import AKS, VirtualMachine
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.database import CosmosDB, AzureSQL
from diagrams.azure.integration import ServiceBus, EventGrid
from diagrams.azure.ml import MachineLearningServiceWorkspaces
from diagrams.oci.database import MongoDB as OCMongoDB
from diagrams.k8s.controlplane import K8S, KubeProxy
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.storage import S3
from diagrams.aws.devtools import CLI
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer
from diagrams.aws.ml import Deepracer
from diagrams.aws.ml import DeepLearningContainers
from diagrams.aws.ml import DeepLearningAmis
from diagrams.azure.compute import AppService
from diagrams.aws.network import NLB, VPCPeering
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import Rekognition
from diagrams.aws.database import RDS
from diagrams.aws.ml import MachineLearning, AutoML
from diagrams.azure.database import ManagedDatabases
from diagrams.aws.security import Shield, ShieldAdvanced
from diagrams.aws.ml import Personalize, Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Deepcomposer