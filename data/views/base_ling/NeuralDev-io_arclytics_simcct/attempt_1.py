```python
from diagrams import Diagram, Component, Node, Group, Rectangle, Text
from diagrams.aws.compute import EC2, ELB, EKS, EC2ContainerService
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, NLB, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, VPC
from diagrams.aws.database import MongoDB, Elasticsearch, Redis
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.ml import Sagemaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.azure.compute import ContainerApps
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, NLB, ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer, VPC
from diagrams.aws.database import MongoDB, Elasticsearch, Redis
from diagrams.aws.storage import S3, EBS, EFS
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.integration import SQS, SNS
from diagrams.k8s.controlplane import K8S, K8SEcossystem, K8SCluster, K8SNode, K8SReplicaSet, K8SDeployment, K8SService, K8SIngress
from diagrams.azure.compute import AKS, AKSCluster, AKSVM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.identity import ManagedIdentity, IAM
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudTrail, CloudWatchLogs
from diagrams.aws.compute import Lambda
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics
from diagrams.oci.database import MongoDB
from diagrams.aws.storage import S3, EBS, EFS, FSx
from diagrams.aws.ml import SageMaker, ML
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws