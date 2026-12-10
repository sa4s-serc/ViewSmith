from diagrams import Diagram, Cluster
from diagrams.onprem.network import WebServer, LoadBalancer
from diagrams.k8s.controlplane import APIServer
from diagrams.onprem.registry import DockerRegistry
from diagrams.onprem.vcs import Git
from diagrams.onprem.iac import Terraform
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.security import Firewall
from diagrams.programming.language import Ruby
from diagrams.generics import Box, Text

with Diagram("Gapfish Deployer: Configuration-First Orchestration View", show_owner=True, direction="TB"):

    # --- Infrastructure Layer (Target Environment) ---
    with Cluster("Infrastructure & Target Environment"):
        k8s_cluster = APIServer("Kubernetes Cluster", "k8s")
        docker_reg = DockerRegistry("Docker Hub / Quay.io", "reg")
        git_repo = Git("Source Control (Git)", "git")
        tf_state = Terraform("State / IaC", "iac")
        monitoring = Prometheus("Observability (Prometheus/Bugsnag)", "obs")
        firewall = Firewall("Network Security", "sec")

    # --- Gapfish Deployer Core Services ---
    with Cluster("Gapfish Deployer Services"):
        web_svc = WebServer("Sinatra / Puma Service", "web")
        cli_tool = Box("depctl CLI Wrapper", "cli")
        event_logger = Box("Event Stream Logger", "logger")
        bugsnag_plugin = Box("Bugsnag Plugin", "bugsnag")

    # --- Core Logic Modules (lib/) ---
    with Cluster("Core Logic (lib/)"):
        orchestrator = Ruby("Deployer.rb", "Orchestrator")
        server_creator = Ruby("DeployServerCreator.rb", "Server Provisioning")
        kube_fetcher = Ruby("KubeResourceFetcher.rb", "K8s Fetcher")
        resource_mod = Ruby("ResourceModifier.rb", "Manifest Modifier")
        git_cmd = Ruby("GitCommander.rb", "Git Abstraction")
        registry_lib = Ruby("RegistryAdapter.rb", "Registry Adapter")
        config_loader = Ruby("ConfigLoader.rb", "Config Manager")
        plugin_mgr = Ruby("PluginManager.rb", "Extensibility")

    # --- Configuration & Runtime (config/) ---
    with Cluster("Configuration & Runtime (config/)"):
        env_vars = Box("Environment Variables", "env")
        yaml_config = Box("YAML Configs", "yaml")
        frozen_deps = Box("Vendor/cache (Frozen Gems)", "deps")

    # --- External/Conceptual Integrations ---
    with Cluster("Strategy & Observability"):
        canary_flow = Text("Canary Release Strategy", "strategy", fill="lightblue", color="blue")
        audit_trail = Text("Audit Logs", "audit", fill="lightyellow", color="orange")

    # --- Relationships & Data Flow ---

    # 1. CLI and Web Service Interface
    cli_tool >> web_svc
    web_svc >> event_logger
    web_svc >> bugsnag_plugin
    firewall >> web_svc

    # 2. Core Logic Interaction
    orchestrator >> server_creator
    orchestrator >> kube_fetcher
    orchestrator >> registry_lib
    orchestrator >> git_cmd
    orchestrator >> resource_mod
    orchestrator << canary_flow  # Strategy influence

    # 3. Data Flow from External Sources
    git_repo >> git_cmd
    docker_reg >> registry_lib
    tf_state >> resource_mod
    env_vars >> config_loader
    yaml_config >> config_loader
    frozen_deps >> config_loader
    config_loader >> plugin_mgr

    # 4. Output to Infrastructure & Observability
    kube_fetcher >> k8s_cluster
    resource_mod >> k8s_cluster
    registry_lib >> docker_reg
    event_logger >> monitoring
    audit_trail >> monitoring

    # 5. Cross-cutting concerns
    web_svc << k8s_cluster  # Service talking to Cluster API

    # --- Styling ---
    orchestrator = orchestrator.replace(color="red", fill="white", border="red")
    cli_tool = cli_tool.replace(color="blue", fill="white", border="blue")
    web_svc = web_svc.replace(color="green", fill="white", border="green")
    infra_nodes = [k8s_cluster, docker_reg, git_repo, tf_state, monitoring, firewall]
    for node in infra_nodes:
        node = node.replace(color="gray", fill="white", border="gray")