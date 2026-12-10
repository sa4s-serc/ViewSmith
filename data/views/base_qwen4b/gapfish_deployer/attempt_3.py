from diagrams import CloudStack, Node
from diagrams.onprem.vcs import Github
from diagrams.onprem.container import Docker
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.logging import Loki
from diagrams.programming.language import Ruby
from diagrams.programming.framework import Sinatra
from diagrams.programming.framework import Rails
from diagrams.k8s.compute import Deployment
from diagrams.k8s.controlplane import Kubelet
from diagrams.onprem.gitops import ArgoCD
from diagrams.custom import Custom
from diagrams.programming.flowchart import StartEnd, Decision

# Define the main components based on the architectural summary
deployer = Node("gapfish_deployer (Ruby/Sinatra)", shape="cylinder", color="#555555", fill="#f0f0f0")
git_repo = Node("Git Repository (Source)", shape="cylinder", color="#333", fill="#e0e0e0")
docker_registry = Node("Container Registry (Docker/Quay)", shape="cylinder", color="#007bff", fill="#d0e0ff")
k8s_cluster = Node("Kubernetes Cluster", shape="cloud", color="#6610f2", fill="#f0e0ff")
bugsnag = Node("Bugsnag (Error Tracking)", shape="hexagon", color="#ff6b00", fill="#fff0e0")
event_logger = Node("Event Stream Logger", shape="parallelogram", color="#28a745", fill="#e0ffe0")
config_loader = Node("Config Loader & Plugins", shape="cylinder", color="#6c757d", fill="#f5f5f5")
depctl_cli = Node("depctl CLI", shape="terminal", color="#343a40", fill="#e0e0e0")

# Module-level components (Internal Logic Classes)
git_commander = Node("GitCommander", shape="box", color="#666", fill="#ddd")
kube_resource_fetcher = Node("KubeResourceFetcher", shape="box", color="#666", fill="#ddd")
resource_modifier = Node("ResourceModifier", shape="box", color="#666", fill="#ddd")
d_registry = Node("d_registry (Docker Hub)", shape="box", color="#007bff", fill="#d0e0ff")
q_registry = Node("q_registry (Quay.io)", shape="box", color="#007bff", fill="#d0e0ff")
deploy_server_creator = Node("DeployServerCreator (Factory)", shape="box", color="#888", fill="#eee")
event_stream_logger_module = Node("EventStreamLogger (Observer)", shape="box", color="#28a745", fill="#e0ffe0")

# Workflow Nodes for readability
fetch_step = Node("Fetch Code", shape="box", color="#28a745", fill="#e0ffe0")
build_step = Node("Build Image", shape="box", color="#007bff", fill="#e0f0ff")
deploy_step = Node("Deploy to K8s", shape="box", color="#6610f2", fill="#ffe0ff")
rollback_step = Node("Canary/Rollback", shape="box", color="#dc3545", fill="#ffe0e0")
log_step = Node("Log Events", shape="box", color="#28a745", fill="#e0ffe0")

# Add arrows and lines to represent connections and flow
# Git Operation
git_repo -> git_commander
git_commander -> fetch_step
fetch_step -> deployer

# Configuration Load
config_loader -> deployer

# Registry Management (Strategy Pattern)
deployer -> d_registry
d_registry -> build_step
deployer -> q_registry
q_registry -> build_step

# Kubernetes Native Operations
deployer -> kube_resource_fetcher
kube_resource_fetcher -> k8s_cluster
deployer -> resource_modifier
resource_modifier -> deploy_step
deploy_step -> k8s_cluster

# Factory Pattern
deployer -> deploy_server_creator
deploy_server_creator -> k8s_cluster

# Observability and Security
deployer -> bugsnag
deployer -> event_stream_logger_module
event_stream_logger_module -> log_step
log_step -> event_logger

# External Interfaces
depctl_cli -> deployer
docker_registry -> d_registry

# Visualize the architecture
CloudStack(
    [
        [git_repo, git_commander, fetch_step, deployer, deploy_server_creator, config_loader, depctl_cli],
        [d_registry, q_registry, docker_registry, build_step],
        [k8s_cluster, kube_resource_fetcher, resource_modifier, deploy_step, rollback_step, Kubelet, Deployment],
        [bugsnag, event_stream_logger_module, log_step, event_logger, Loki, Prometheus],
    ]
)