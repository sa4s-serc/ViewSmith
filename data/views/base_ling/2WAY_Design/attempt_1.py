from diagrams import Diagram, Node, Edge
from diagrams.aws.general import Client, General
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield, GuardDuty
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE
from diagrams.aws.compute import EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import DirectConnect, NATGateway, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import Aurora
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE
from diagrams.aws.compute import EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import DirectConnect, NATGateway, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import Aurora
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE
from diagrams.aws.compute import EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import DirectConnect, NATGateway, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import Aurora
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE
from diagrams.aws.compute import EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import DirectConnect, NATGateway, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import Aurora
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE
from diagrams.aws.compute import EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import DirectConnect, NATGateway, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import Aurora
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE
from diagrams.aws.compute import EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELBApplicationLoadBalancer, ELBClassicLoadBalancer, ELBNetworkLoadBalancer
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import DirectConnect, NATGateway, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.aws.database import Aurora
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCustomerGateway
from diagrams.aws.security import IAM, KMS, WAF, Shield
from diagrams.aws.ml import SageMaker
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.compute import KubernetesServices
from diagrams.k8s.controlplane import KubeProxy, Kubelet
from diagrams.k8s.network import Ingress
from diagrams.programming.framework import Flask
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.azure.database import CosmosDB
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.ml import DeepLearningAmis
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.compute import GKE