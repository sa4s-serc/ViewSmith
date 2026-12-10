from diagrams import Diagram, Node, Edge
from diagrams.aws.general import Client, General
from diagrams.aws.compute import EC2, EB, EKS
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

with Diagram("2WAY_Design", show=False):
    # Core components
    identifi = Node("Identifi", fillcolor="#4A90D9", color="#FFFFFF")
    twentyway = Node("2WAY", fillcolor="#50C878", color="#FFFFFF")
    whitepaper = Node("Whitepaper", fillcolor="#F5A623", color="#FFFFFF")
    faq = Node("FAQ", fillcolor="#D35400", color="#FFFFFF")
    
    # Data exchange components
    data_exchange = Node("Data Exchange", fillcolor="#7B68EE", color="#FFFFFF")
    privacy_layer = Node("Privacy Layer", fillcolor="#8E44AD", color="#FFFFFF")
    trusted_party = Node("Trusted Party", fillcolor="#27AE60", color="#FFFFFF")
    
    # Infrastructure
    k8s_cluster = Node("K8s Cluster", fillcolor="#3498DB", color="#FFFFFF")
    cloud_watch = Node("CloudWatch", fillcolor="#1ABC9C", color="#FFFFFF")
    cloud_trail = Node("CloudTrail", fillcolor="#34495E", color="#FFFFFF")
    s3_storage = Node("S3 Storage", fillcolor="#95A5A6", color="#FFFFFF")
    aurora_db = Node("Aurora DB", fillcolor="#2980B9", color="#FFFFFF")
    cosmos_db = Node("Cosmos DB", fillcolor="#16A085", color="#FFFFFF")
    kafka = Node("Kafka", fillcolor="#D4AC0D", color="#FFFFFF")
    prometheus = Node("Prometheus", fillcolor="#E74C3C", color="#FFFFFF")
    
    # Compute
    ec2 = Node("EC2", fillcolor="#34495E", color="#FFFFFF")
    eks = Node("EKS", fillcolor="#17A589", color="#FFFFFF")
    eks_cluster = Node("EKS Cluster", fillcolor="#1ABC9C", color="#FFFFFF")
    lambda = Node("Lambda", fillcolor="#8E44AD", color="#FFFFFF")
    elasticsearch = Node("Elasticsearch", fillcolor="#3498DB", color="#FFFFFF")
    
    # API & Integration
    api_gateway = Node("API Gateway", fillcolor="#F39C12", color="#FFFFFF")
    rest_api = Node("REST API", fillcolor="#27AE60", color="#FFFFFF")
    message_queue = Node("Message Queue", fillcolor="#2C3E50", color="#FFFFFF")
    event_bus = Node("Event Bus", fillcolor="#7F8C8D", color="#FFFFFF")
    
    # Security
    waf = Node("WAF", fillcolor="#C0392B", color="#FFFFFF")
    shield = Node("Shield", fillcolor="#E67E22", color="#FFFFFF")
    iam = Node("IAM", fillcolor="#8E44AD", color="#FFFFFF")
    kms = Node("KMS", fillcolor="#2980B9", color="#FFFFFF")
    secret_manager = Node("Secrets Manager", fillcolor="#34495E", color="#FFFFFF")
    
    # Analytics
    data_lake = Node("Data Lake", fillcolor="#16A085", color="#FFFFFF")
    ml_service = Node("ML Service", fillcolor="#9B59B6", color="#FFFFFF")
    
    # External
    identifi_external = Node("Identifi (External)", fillcolor="#95A5A6", color="#FFFFFF")
    
    # Connections and edges
    Edge(identifi, twentyway)
    Edge(whitepaper, faq)
    Edge(twoWay, data_exchange)
    Edge(twoWay, privacy_layer)
    Edge(twoWay, trusted_party)
    Edge(data_exchange, kafka)
    Edge(data_exchange, aurora_db)
    Edge(data_exchange, cosmos_db)
    Edge(data_exchange, secret_manager)
    Edge(privacy_layer, waf)
    Edge(privacy_layer, shield)
    Edge(privacy_layer, kms)
    Edge(trusted_party, data_exchange)
    Edge(kafka, prometheus)
    Edge(kafka, elasticsearch)
    Edge(kafka, data_lake)
    Edge(ec2, k8s_cluster)
    Edge(eks, k8s_cluster)
    Edge(eks, eks_cluster)
    Edge(eks_cluster, lambda)
    Edge(lambda, data_exchange)
    Edge(rest_api, api_gateway)
    Edge(api_gateway, data_exchange)
    Edge(rest_api, twoWay)
    Edge(rest_api, privacy_layer)
    Edge(rest_api, kafka)
    Edge(elasticsearch, data_exchange)
    Edge(elasticsearch, kafka)
    Edge(event_bus, twoWay)
    Edge(event_bus, privacy_layer)
    Edge(cloud_watch, twoWay)
    Edge(cloud_watch, prometheus)
    Edge(cloud_trail, twoWay)
    Edge(cloud_trail, data_lake)
    Edge(s3_storage, data_lake)
    Edge(s3_storage, aurora_db)
    Edge(s3_storage, cosmos_db)
    Edge(iam, k8s_cluster)
    Edge(iam, twoWay)
    Edge(iam, kafka)
    Edge(kms, data_exchange)
    Edge(secret_manager, twoWay)
    Edge(eks, kafka)
    Edge(aws, identifi_external)
    Edge(aws, k8s_cluster)
    Edge(aws, data_exchange)
    Edge(aws, s3_storage)
    Edge(aws, aurora_db)
    Edge(aws, cosmos_db)
    Edge(aws, kafka)
    Edge(aws, prometheus)
    Edge(aws, cloud_watch)
    Edge(aws, cloud_trail)
    Edge(aws, aws)
    Edge(aws, waf)
    Edge(aws, shield)
    Edge(aws, iam)
    Edge(aws, kms)
    Edge(aws, secret_manager)
    Edge(aws, lambda)
    Edge(aws, elasticsearch)
    Edge(aws, api_gateway)
    Edge(aws, event_bus)
    Edge(aws, data_lake)
    Edge(aws, ml_service)
    Edge(aws, k8s_cluster)
    Edge(aws, kafka)
    Edge(aws, prometheus)
    Edge(aws, cloud_watch)
    Edge(aws, cloud_trail)
    Edge(aws, s3_storage)
    Edge(aws, aurora_db)
    Edge(aws, cosmos_db)
    Edge(aws, twoWay)
    Edge(aws, privacy_layer)
    Edge(aws, trusted_party)