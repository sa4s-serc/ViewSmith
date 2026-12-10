from diagrams import Diagram, Cluster
from diagrams.programming.language import Ruby
from diagrams.onprem.network import WebServer, LoadBalancer
from diagrams.k8s.controlplane import APIServer
from diagrams.onprem.registry import DockerRegistry
from diagrams.onprem.vcs import Git
from diagrams.onprem.iac import Terraform
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.security import Firewall
from diagrams.onprem.queue import Kafka
from diagrams.generics import Box, Text

with Diagram("Gapfish Deployer: Configuration-First Orchestration View", show_owner=True):

    # Infrastructure Layer
    with Cluster("Infrastructure (Target Environment)"):
        k8s_cluster = APIServer("Kubernetes Cluster")
        docker_reg = DockerRegistry("Docker Hub / Quay.io")
        git_repo = Git("Source Control (Git)")
        tf_state = Terraform("State / IaC")
        monitoring = Prometheus("Prometheus / Bugsnag")

    # Core Application Services
    with Cluster("Gapfish Deployer Services"):
        web_svc = WebServer("Sinatra / Puma Service")
        cli_tool = Box("depctl CLI Wrapper")
        event_logger = Box("Event Stream Logger")
        bugsnag_plugin = Box("Bugsnag Plugin")

    # Core Logic Modules (Lib)
    with Cluster("Core Logic (lib/)"):
        orchestrator = Ruby("Deployer.rb", "Orchestrator")
        server_creator = Ruby("DeployServerCreator.rb", "Server Provisioning")
        kube_fetcher = Ruby("KubeResourceFetcher.rb", "K8s Fetcher")
        resource_mod = Ruby("ResourceModifier.rb", "Manifest Modifier")
        git_cmd = Ruby("GitCommander.rb", "Git Abstraction")
        registry_lib = Ruby("RegistryLib", "Registry Adapter (Docker/Quay)")
        config_loader = Ruby("ConfigLoader.rb", "Config Manager")
        plugin_mgr = Ruby("PluginManager", "Extensibility Layer")

    # Configuration & Runtime
    with Cluster("Configuration & Runtime (config/)"):
        env_vars = Box("Environment Variables")
        yaml_config = Box("YAML Configs")
        frozen_deps = Box("Vendor/cache (Frozen Gems)")

    # External Integrations
    with Cluster("External Integrations"):
        canary_flow = Text("Canary Release Strategy")
        audit_trail = Text("Audit Logs")

    # Relationships & Flow
    # CLI and Web Service interface
    cli_tool >> web_svc
    web_svc >> event_logger
    web_svc >> bugsnag_plugin

    # Core Logic Interaction
    orchestrator >> server_creator
    orchestrator >> kube_fetcher
    orchestrator >> registry_lib
    orchestrator >> git_cmd
    orchestrator >> resource_mod
    orchestrator >> config_loader
    config_loader >> plugin_mgr

    # Data Flow from External Sources
    git_repo >> git_cmd
    docker_reg >> registry_lib
    tf_state >> resource_mod
    env_vars >> config_loader
    yaml_config >> config_loader
    frozen_deps >> config_loader

    # Output to Infrastructure & Observability
    kube_fetcher >> k8s_cluster
    resource_mod >> k8s_cluster
    registry_lib >> docker_reg
    event_logger >> monitoring
    audit_trail >> monitoring

    # Lifecycle Strategy
    orchestrator << canary_flow

    # Cross-cutting concerns
    firewall >> web_svc
    web_svc << k8s_cluster

    # Styling
    orchestrator = orchestrator.replace(color="red", fill="white", border="red")
    cli_tool = cli_tool.replace(color="blue", fill="white", border="blue")
    web_svc = web_svc.replace(color="green", fill="white", border="green")
    infra_nodes = [k8s_cluster, docker_reg, git_repo, tf_state, monitoring]
    for node in infra_nodes:
        node = node.replace(color="gray", fill="white", border="gray")