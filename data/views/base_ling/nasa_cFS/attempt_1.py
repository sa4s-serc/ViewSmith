from diagrams import Diagram, Node, Edge, Group
from diagrams.aws.compute import EC2, EC2Instance, EC2ContainerRegistry, EC2SpotInstance, EC2ImageBuilder
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, KMS, SecretsManager
from diagrams.aws.storage import S3, S3Glacier, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.compute import Lambda, ECS, ALB, ELB, ELBClassic
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistryImage, EC2ContainerRegistryRegistry
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer
from diagrams.aws.compute import EC2Instances, EC2Instance
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs
from diagrams.aws.analytics import Kinesis, KinesisDataAnalytics, KinesisDataFirehose
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.devtools import CLI, DeveloperTools, SDK
from diagrams.gcp.compute import GKE, KubernetesEngine, GKEOnPrem
from diagrams.k8s.controlplane import KProxy, Kubelet, KubeProxy
from diagrams.k8s import Pod, Deployment, Service
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MongoDB, PostgreSQL, MySQL
from diagrams.programming.framework import Python, NodeJS, Go, Rust, Csharp
from diagrams.programming.language import Bash, SQL
from diagrams.generic.os import Linux, Ubuntu, Windows