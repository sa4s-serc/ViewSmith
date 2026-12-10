from diagrams import Diagram, Node, Component, Group
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog
from diagrams.programming.language import Scala, Python, Java, Go, Rust, Ruby
from diagrams.programming.framework import Angular, React, Vue, Nextjs
from diagrams.generic.virtualization import VMware, QEMU
from diagrams.oci import OCI, OCICompute, OCIControlPlane
from diagrams.azure import Azure
from diagrams.aws.migration import Snowball, MigrationHub
from diagrams.aws.satellite import Satellite
from diagrams.aws.management import ManagementConsole, SystemsManager
from diagrams.aws.analytics import Kinesis, Redshift, Athena, QuickSight
from diagrams.aws.ml import Rekognition, SageMaker, Polly
from diagrams.aws.blockchain import ManagedBlockchain, QLDB
from diagrams.aws.integration import EventBridge, SNS, SQS, MQ
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.aws.compute import EC2, EC2Instance, EC2SpotInstance, EC2ContainerRegistry
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCCustomerGateway, VPCElasticNetworkAdapter, VPCInterface
from diagrams.aws.storage import S3, S3Bucket, S3Object, S3Glacier
from diagrams.aws.management import CloudWatch, CloudWatchAlarm, CloudWatchLogs, CloudTrail
from diagrams.aws.security import IAM, KMS, SecretsManager, Shield, WAF
from diagrams.k8s.controlplane import Kubernetes, K8sCluster, K8sDeployment, K8sService, K8sPod, K8sIngress
from diagrams.k8s.rbac import Role, RoleBinding, ServiceAccount
from diagrams.azure.compute import VirtualMachine, VirtualMachineScaleSet, AKS, AzureContainerInstance
from diagrams.azure.network import LoadBalancer, TrafficManager, VirtualNetwork, VirtualNetworkGateway
from diagrams.azure.identity import ManagedIdentity, AzureAD
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.programming.framework import Spring, Flask, Django, NodeJs
from diagrams.onprem.queue import Kafka, RabbitMQ, ZeroMQ
from diagrams.onprem.tracing import Tempo
from diagrams.aws.ml import SageMaker, MachineLearning
from diagrams.aws.database import Aurora, DynamoDB, RDS, MongoDB
from diagrams.gcp.compute import GKE, KubernetesEngine, CloudRun
from diagrams.aws.compute import Lambda, ECS, ECR, EKS
from diagrams.aws.network import ELB, NLB, ALB, Route53
from diagrams.aws.storage import EBS, EFS, S3Glacier
from diagrams.aws.security import SecurityHub, GuardDuty, Inspector
from diagrams.aws.management import OpsWorks, Config, CloudFormation
from diagrams.aws.monitoring import Prometheus, Grafana, Datadog