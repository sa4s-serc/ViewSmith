```python
from diagrams import Diagram, Node, Component, Connection
from diagrams.aws.compute import EC2, ELB, EKS, ECR, IAM, CloudFront, ALB
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, Subnet, VCN
from diagrams.aws.security import KMS, SecretsManager, IAMRole, IAMPolicy
from diagrams.aws.storage import S3, EFS, EBS, EBSVolume
from diagrams.k8s.controlplane import K8S, K8SCluster, K8SService, K8SDeployment, K8SJob, K8SStatefulSet
from diagrams.k8s.compute import Deployment, StatefulSet, CronJob, DaemonSet
from diagrams.k8s.rbac import ClusterRole, ClusterRoleBinding, ServiceAccount
from diagrams.k8s.podconfig import ConfigMap, Secret
from diagrams.azure.compute import AKS, ContainerApps, ContainerRegistry
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.database import CosmosDB, Aurora, RDS
from diagrams.azure.integration import LogicApps, ServiceBus
from diagrams.aws.integration import SNS, SQS, EventBridge, MQ
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows
from diagrams.aws.management import IAM, CloudWatch, Config, DynamoDB
from diagrams.aws.satellite import Satellite
from diagrams.aws.analytics import Kinesis, Elasticsearch
from diagrams.aws.blockchain import ManagedBlockchain
from diagrams.azure.iot import IoTHub
from diagrams.aws.compute import Lambda, Fargate
from diagrams.aws.network import ALB, NLB, ELB, Route53
from diagrams.aws.ml import Rekognition, SageMaker
from diagrams.aws.security import Shield, WAF
from diagrams.aws.enduser import Workdocs, Worklink
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.management import SystemsManager, ParameterStore
from diagrams.aws.monitoring import CloudWatch, Prometheus
from diagrams.aws.storage import S3, EFS, EBS
from diagrams.aws.compute import EC2, EKS, ECR, ECS, Lambda, Fargate
from diagrams.aws.network import VPC, VPCPeering, Subnet, VCN, NATGateway
from diagrams.aws.security import IAM, IAMRole, SecretsManager, KMS
from diagrams.aws.ml import SageMaker, MLPipeline
from diagrams.aws.monitoring import Prometheus, Grafana, CloudWatch
from diagrams.aws.devtools import CLI, CodePipeline
from diagrams.programming.framework import Python, Ruby
from diagrams.onprem.container import Docker, Kubernetes
from diagrams.onprem.database import PostgreSQL, MongoDB
from diagrams.onprem.ci import GitHubActions, Jenkins
from diagrams.oci.compute import EKS, ECR, ECS
from diagrams.oci.database import RDS, MongoDB
from diagrams.oci.monitoring import Prometheus, Grafana
from diagrams.programming.flowchart import Flow, Decision, Loop
from diagrams.generic.os import Linux, Ubuntu, Windows

d = Diagram("gapfish_deployer", show=True)

with d:
    # Infrastructure Layer
    with d.subgraph("Infrastructure"):
        d.node("Dockerfile", style="filled", fillcolor="#1a1a2e", textcolor="white")
        d.node("docker-compose.yml", style="filled", fillcolor="#16213e", textcolor="white")
        d.node("kubernetes/deploy.yml", style="filled", fillcolor="#1a1a2e", textcolor="white")
        d.node("kubernetes/svc.yml", style="filled", fillcolor="#1a1a2e", textcolor="white")
        d.node("codeship-services.yml", style="filled", fillcolor="#1a1a2e", textcolor="white")
        d.node("codeship-steps.yml", style="filled", fillcolor="#1a1a2e", textcolor="white")

    # Service Layer
    with d.subgraph("Service Layer"):
        d.node("deployer.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("config_loader.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("git_commander.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("repo_fetcher.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("kube_resource_fetcher.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("quay_registry.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("resource_modifier.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("event_stream_logger.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("command.rb", style="filled", fillcolor="#0f3460", textcolor="white")
        d.node("tags.rb", style="filled", fillcolor="#0f3460", textcolor="white")

    # Web Layer
    with d.subgraph("Web Layer"):
        d.node("deploy_server_creator.rb", style="filled", fillcolor="#16213e", textcolor="white")
        d.node("Sinatra", style="filled", fillcolor="#e94560", textcolor="white")
        d.node("Puma", style="filled", fillcolor="#e94560", textcolor="white")
        d.node("Rack", style="filled", fillcolor="#e94560", textcolor="white")

    # Plugin Layer
    with d.subgraph("Plugin Layer"):
        d.node("plugins/", style="filled", fillcolor="#533483", textcolor="white")
        d.node("plugins.rb", style="filled", fillcolor="#533483", textcolor="white")
        d.node("bugsnag.rb", style="filled", fillcolor="#533483", textcolor="white")

    # Kubernetes Components
    with d.subgraph("Kubernetes"):
        d.node("K8S", style="filled", fillcolor="#2d3436", textcolor="white")
        d.node("K8SCluster", style="filled", fillcolor="#636e72", textcolor="white")
        d.node("K8SService", style="filled", fillcolor="#636e72", textcolor="white")
        d.node("K8SDeployment", style="filled", fillcolor="#b2bec3", textcolor="white")
        d.node("K8SJob", style="filled", fillcolor="#b2bec3", textcolor="white")
        d.node("K8SStatefulSet", style="filled", fillcolor="#b2bec3", textcolor="white")
        d.node("Deployment", style="filled", fillcolor="#dfe6e9", textcolor="black")
        d.node("StatefulSet", style="filled", fillcolor="#dfe6e9", textcolor="black")
        d.node("CronJob", style="filled", fillcolor="#dfe6e9", textcolor="black")
        d.node("DaemonSet", style="filled", fillcolor="#dfe6e9", textcolor="black")
        d.node("ConfigMap", style="filled", fillcolor="#dfe6e9", textcolor="black")
        d.node("Secret", style="filled", fillcolor="#dfe6e9", textcolor="black")

    # Container & Registry
    with d.subgraph("Container & Registry"):
        d.node("Quay.io", style="filled", fillcolor="#6c5ce7", textcolor="white")
        d.node("Docker", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("Docker Compose", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("Container Registry", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("CI/CD", style="filled", fillcolor="#0984e3", textcolor="white")

    # CI/CD & Gateway
    with d.subgraph("CI/CD & Gateway"):
        d.node("GitHubActions", style="filled", fillcolor="#2d3436", textcolor="white")
        d.node("Jenkins", style="filled", fillcolor="#2d3436", textcolor="white")
        d.node("CodePipeline", style="filled", fillcolor="#2d3436", textcolor="white")
        d.node("ALB", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("NLB", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("ELB", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("Route53", style="filled", fillcolor="#0984e3", textcolor="white")

    # Data & Compute
    with d.subgraph("Data & Compute"):
        d.node("S3", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("EBS", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("EFS", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("ECR", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("EKS", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("RDS", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("CosmosDB", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("DynamoDB", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("Lambda", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("Fargate", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("EC2", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("KMS", style="filled", fillcolor="#0984e3", textcolor="white")
        d.node("SecretsManager", style="filled", fillcolor="#0984e3", textcolor="white")

    # Monitoring & Observability
    with d.subgraph("Monitoring & Observability"):
        d.node("Prometheus", style="filled", fillcolor="#e17055", textcolor="white")
        d.node("Grafana", style="filled", fillcolor="#e17055", textcolor="white")
        d.node("CloudWatch", style="filled", fillcolor="#e17055", textcolor="white")
        d.node("Datadog", style="filled", fillcolor="#e17055", textcolor="white")

    # Management
    with d.subgraph("Management"):
        d.node("IAM", style="filled", fillcolor="#6c5ce7", textcolor="white")
        d.node("CloudWatch", style="filled", fillcolor="#6c5ce7", textcolor="white")
        d.node("Config", style="filled", fillcolor="#6c5ce7", textcolor="white")
        d.node("DynamoDB", style="filled", fillcolor="#6c5ce7", textcolor="white")
        d.node("SystemsManager", style="filled", fillcolor="#6c5ce7", textcolor="white")
        d.node("ParameterStore", style="filled", fillcolor="#6c5ce7", textcolor="white")

    # External Services
    with d.subgraph("External Services"):
        d.node("GitHub", style="filled", fillcolor="#007bff", textcolor="white")
        d.node("GitLab", style="filled", fillcolor="#007bff", textcolor="white")
        d.node("Codeship", style="filled", fillcolor="#007bff", textcolor="white")
        d.node("Quay.io", style="filled", fillcolor="#007bff", textcolor="white")
        d.node("Docker Hub", style="filled", fillcolor="#007bff", textcolor="white")

    # Communication Arrows (Service-to-Service)
    d.connection("deployer.rb", "kube_resource_fetcher.rb", style="solid", arrowstyle="->")
    d.connection("deployer.rb", "quay_registry.rb", style="solid", arrowstyle="->")
    d.connection("deployer.rb", "resource_modifier.rb", style="solid", arrowstyle="->")
    d.connection("deployer.rb", "event_stream_logger.rb", style="solid", arrowstyle="->")
    d.connection("kube_resource_fetcher.rb", "K8S", style="solid", arrowstyle="->")
    d.connection("quay_registry.rb", "Container Registry", style="solid", arrowstyle="->")
    d.connection("resource_modifier.rb", "K8S", style="solid", arrowstyle="->")
    d.connection("event_stream_logger.rb", "Prometheus", style="solid", arrowstyle="->")
    d.connection("deploy_server_creator.rb", "Sinatra", style="solid", arrowstyle="->")
    d.connection("K8S", "K8SService", style="solid", arrowstyle="->")
    d.connection("K8S", "K8SDeployment", style="solid", arrowstyle="->")
    d.connection("K8S", "K8SJob", style="solid", arrowstyle="->")
    d.connection("K8S", "K8SStatefulSet", style="solid", arrowstyle="->")
    d.connection("K8S", "ConfigMap", style="solid", arrowstyle="->")
    d.connection("K8S", "Secret", style="solid", arrowstyle="->")
    d.connection("ALB", "K8S", style="solid", arrowstyle="->")
    d.connection("NLB", "K8S", style="solid", arrowstyle="->")
    d.connection("ELB", "K8S", style="solid", arrowstyle="->")
    d.connection("S3", "K8S", style="solid", arrowstyle="->")
    d.connection("ECR", "K8S", style="solid", arrowstyle="->")
    d.connection("EKS", "K8S", style="solid", arrowstyle="->")
    d.connection("RDS", "K8S", style="solid", arrowstyle="->")
    d.connection("Lambda", "K8S", style="solid", arrowstyle="->")
    d.connection("Fargate", "K8S", style="solid", arrowstyle="->")
    d.connection("Prometheus", "deployer.rb", style="solid", arrowstyle="->")
    d.connection("Grafana", "deployer.rb", style="solid", arrowstyle="->")
    d.connection("CloudWatch", "deployer.rb", style="solid", arrowstyle="->")
    d.connection("GitHubActions", "deployer.rb", style="solid", arrowstyle="->")
    d.connection("Jenkins", "deployer.rb", style="solid",