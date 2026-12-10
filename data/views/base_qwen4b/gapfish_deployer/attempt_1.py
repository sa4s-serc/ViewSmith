from diagrams import Cloud, CloudStack, Node, CloudProvider
from diagrams.aws.general import Client
from diagrams.aws.general import Server
from diagrams.k8s.controlplane import API
from diagrams.k8s.controlplane import APIServer
from diagrams.k8s.compute import Deployment
from diagrams.onprem.vcs import Github
from diagrams.onprem.network import Consul
from diagrams.onprem.container import Docker
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.logging import Loki
from diagrams.onprem.registry import Harbor
from diagrams.programming.language import Ruby

# Define the main components based on the architectural summary
deployer = Node("gapfish_deployer (Ruby/Sinatra)", shape="cube", color="#555555", fill="#f0f0f0")
git_repo = Node("Git Repository (Source)", shape="circle", color="#333", fill="#e0e0e0")
docker_registry = Node("Docker/Quay Registry", shape="cylinder", color="#007bff", fill="#d0e0ff")
k8s_cluster = Node("Kubernetes Cluster", shape="cloud", color="#6610f2", fill="#f0e0ff")
bugsnag = Node("Bugsnag (Error Tracking)", shape="hexagon", color="#ff6b00", fill="#fff0e0")
event_logger = Node("Event Stream Logger", shape="parallelogram", color="#28a745", fill="#e0ffe0")
config_loader = Node("Config Loader & Plugins", shape="cylinder", color="#6c757d", fill="#f5f5f5")
depctl_cli = Node("depctl CLI", shape="terminal", color="#343a40", fill="#e0e0e0")
git_commander = Node("GitCommander", shape="box", color="#666", fill="#ddd")
kube_resource_fetcher = Node("KubeResourceFetcher", shape="box", color="#666", fill="#ddd")
resource_modifier = Node("ResourceModifier", shape="box", color="#666", fill="#ddd")
d_registry = Node("d_registry (Docker Hub)", shape="cylinder", color="#007bff", fill="#d0e0ff")
q_registry = Node("q_registry (Quay.io)", shape="cylinder", color="#007bff", fill="#d0e0ff")
deploy_server_creator = Node("DeployServerCreator (Factory)", shape="box", color="#888", fill="#eee")
event_stream_logger_module = Node("EventStreamLogger (Observer)", shape="box", color="#28a745", fill="#e0ffe0")

# Add arrows and lines to represent connections and flow
# Git Operation
git_repo -> git_commander
git_commander -> deployer

# Configuration Load
config_loader -> deployer

# Registry Management (Strategy Pattern)
deployer -> d_registry
deployer -> q_registry

# Kubernetes Native Operations
deployer -> kube_resource_fetcher
kube_resource_fetcher -> k8s_cluster
deployer -> resource_modifier
resource_modifier -> k8s_cluster

# Factory Pattern
deployer -> deploy_server_creator
deploy_server_creator -> k8s_cluster

# Observability and Security
deployer -> bugsnag
deployer -> event_logger
deployer -> event_stream_logger_module
event_stream_logger_module -> event_logger

# External Interfaces
deployer -> depctl_cli
deployer -> docker_registry

# Visualize the architecture
CloudStack(
    [
        [git_repo, git_commander, deployer, deploy_server_creator, config_loader, depctl_cli],
        [d_registry, q_registry, docker_registry],
        [k8s_cluster, kube_resource_fetcher, resource_modifier, Consul],
        [bugsnag, event_logger, event_stream_logger_module, Prometheus, Loki, Harbor],
    ]
)