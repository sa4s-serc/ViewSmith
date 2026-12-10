from diagrams import Diagram, Cluster
from diagrams.onprem.programming import GoServer
from diagrams.onprem.inmemory import LruCache
from diagrams.onprem.database import LevelDB
from diagrams.onprem.network import Nginx, Reactor
from diagrams.onprem.security import Cryptography, HSM, SSL
from diagrams.programming.language import Go
from diagrams.generic.os import Linux
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.iac import Terraform
from diagrams.k8s.controlplane import Kubernetes
from diagrams.k8s.compute import Pod
from diagrams.k8s.network import Service
from diagrams.onprem.workflow import Jenkins
from diagrams.gcp.compute import ComputeEngine, GKE
from diagrams.gcp.logging import CloudLogging
from diagrams.gcp.monitoring import CloudMonitoring
from diagrams.gcp.ml import VertexAI
from diagrams.gcp.storage import CloudStorage
from diagrams.onprem.analytics import Prometheus, Grafana

with Diagram("Bytom Server Architecture", show=False, direction="TB", ratio="compress"):
    
    # --- Client & Edge Layer ---
    with Cluster("Client & Edge Layer"):
        WebClients("Web Clients / Wallets")
        LoadBalancer("GCP / AWS Load Balancer")
        CDN("CloudFront CDN")
        SSL_Termination("SSL Termination (TLS 1.2+)")
        
        WebClients.to(CDN)
        CDN.to(LoadBalancer)
        LoadBalancer.to(SSL_Termination)
        LoadBalancer.to(Reactor("P2P Reactor (Reactor Pattern)"))
        SSL_Termination.to(Reactor)
        
    # --- Core Application Layer (Bytom Node) ---
    with Cluster("Core Application Layer"):
        with Cluster("Bytom Core Node (Go)"):
            CoreNode("Bytom Core Node (Go)")
            CoreNode.to(GoServer("Stack-Based VM (Go)"))
            CoreNode.to(GoServer("Validation Engine"))
            CoreNode.to(GoServer("TX Builder (Builder Pattern)"))
            CoreNode.to(GoServer("Consensus Engine"))
            CoreNode.to(GoServer("I18n Engine (Gonum Strategy)"))
            CoreNode.to(Cryptography("Crypto Primitives (Ed25519/Scrypt)"))
            CoreNode.to(HSM("HSM Interface (Pseudohsm)"))
            
            # Storage & Caching within Node
            CoreNode.to(LruCache("LRU Cache (Hot Data)"))
            CoreNode.to(LevelDB("LevelDB Backend (UTXO/Blocks)"))
            CoreNode.to(Nginx("Internal RPC/API Server"))
            
            # Network Communication
            Reactor.to(CoreNode)
            Nginx.to(CoreNode)
            
        with Cluster("Infrastructure Orchestration"):
            K8s("Kubernetes Cluster (GKE)")
            Pod("Bytom Node Pod").to(K8s)
            Service("Internal Services (gRPC)").to(K8s)
            
            # CI/CD Pipeline
            CI_CD("GitHub Actions / CI/CD")
            Build_Server("Build Server")
            IaC("Terraform / Ansible")
            
            CI_CD.to(Build_Server)
            Build_Server.to(IaC)
            IaC.to(K8s)
            
            # Note: Using generic Kubernetes nodes as specific GKE nodes for custom Go services might not exist in the library
            # but we represent the orchestration concept.
            from diagrams.k8s.controlplane import Master
            K8s.to(Master)

    # --- External Integrations (GCP & AI/ML) ---
    with Cluster("External Integrations"):
        with Cluster("Google Cloud Platform (GCP)"):
            GCP_Compute("Compute Engine / GKE")
            GCP_Storage("Cloud Storage")
            GCP_Log("Cloud Logging")
            GCP_Mon("Cloud Monitoring")
            GCP_DLP("Cloud DLP (PII Scanning)")
            GCP_AI("Vertex AI / ML APIs")
            GCP_Speech("Speech-to-Text")
            GCP_Vision("Vision API")
            
        # Connections from Core Node to GCP
        CoreNode.to(GCP_Compute)
        CoreNode.to(GCP_Log)
        CoreNode.to(GCP_Mon)
        CoreNode.to(GCP_DLP)
        CoreNode.to(GCP_AI)
        CoreNode.to(GCP_Speech)
        CoreNode.to(GCP_Vision)
        
        # Observability
        Observability("Observability Stack")
        Observability.to(Prometheus)
        Observability.to(Grafana)
        
        CoreNode.to(Observability)
        GCP_Log.to(Observability)
        GCP_Mon.to(Observability)

    # --- Physical & Base Layer ---
    with Cluster("Physical & Base Layer"):
        Linux("Linux OS")
        Docker("Docker Engine")
        EC2("EC2 / Compute Instances")
        CloudStorage
        VPC("Virtual Private Cloud")
        
        Pod.to(Docker)
        Docker.to(Linux)
        EC2.to(Linux)
        EC2.to(VPC)
        GCP_Compute.to(EC2)
        CloudStorage.to(GCP_Storage)
        CloudStorage.to(EC2)

with Diagram("Bytom Server Architecture", show=True, direction="TB"):
    
    # --- Client & Edge Layer ---
    with Cluster("Client & Edge Layer"):
        WebClients("Web Clients / Wallets")
        LoadBalancer("GCP / AWS Load Balancer")
        CDN("CloudFront CDN")
        SSL_Termination("SSL Termination (TLS 1.2+)")
        
        WebClients.to(CDN)
        CDN.to(LoadBalancer)
        LoadBalancer.to(SSL_Termination)
        LoadBalancer.to(Reactor("P2P Reactor (Reactor Pattern)"))
        SSL_Termination.to(Reactor)
        
    # --- Core Application Layer (Bytom Node) ---
    with Cluster("Core Application Layer"):
        with Cluster("Bytom Core Node (Go)"):
            CoreNode("Bytom Core Node (Go)")
            CoreNode.to(GoServer("Stack-Based VM (Go)"))
            CoreNode.to(GoServer("Validation Engine"))
            CoreNode.to(GoServer("TX Builder (Builder Pattern)"))
            CoreNode.to(GoServer("Consensus Engine"))
            CoreNode.to(GoServer("I18n Engine (Gonum Strategy)"))
            CoreNode.to(Cryptography("Crypto Primitives (Ed25519/Scrypt)"))
            CoreNode.to(HSM("HSM Interface (Pseudohsm)"))
            
            # Storage & Caching within Node
            CoreNode.to(LruCache("LRU Cache (Hot Data)"))
            CoreNode.to(LevelDB("LevelDB Backend (UTXO/Blocks)"))
            CoreNode.to(Nginx("Internal RPC/API Server"))
            
            # Network Communication
            Reactor.to(CoreNode)
            Nginx.to(CoreNode)
            
        with Cluster("Infrastructure Orchestration"):
            K8s("Kubernetes Cluster (GKE)")
            Pod("Bytom Node Pod").to(K8s)
            Service("Internal Services (gRPC)").to(K8s)
            
            # CI/CD Pipeline
            CI_CD("GitHub Actions / CI/CD")
            Build_Server("Build Server")
            IaC("Terraform / Ansible")
            
            CI_CD.to(Build_Server)
            Build_Server.to(IaC)
            IaC.to(K8s)
            
            # Note: Using generic Kubernetes nodes as specific GKE nodes for custom Go services might not exist in the library
            # but we represent the orchestration concept.
            from diagrams.k8s.controlplane import Master
            K8s.to(Master)

    # --- External Integrations (GCP & AI/ML) ---
    with Cluster("External Integrations"):
        with Cluster("Google Cloud Platform (GCP)"):
            GCP_Compute("Compute Engine / GKE")
            GCP_Storage("Cloud Storage")
            GCP_Log("Cloud Logging")
            GCP_Mon("Cloud Monitoring")
            GCP_DLP("Cloud DLP (PII Scanning)")
            GCP_AI("Vertex AI / ML APIs")
            GCP_Speech("Speech-to-Text")
            GCP_Vision("Vision API")
            
        # Connections from Core Node to GCP
        CoreNode.to(GCP_Compute)
        CoreNode.to(GCP_Log)
        CoreNode.to(GCP_Mon)
        CoreNode.to(GCP_DLP)
        CoreNode.to(GCP_AI)
        CoreNode.to(GCP_Speech)
        CoreNode.to(GCP_Vision)
        
        # Observability
        Observability("Observability Stack")
        Observability.to(Prometheus)
        Observability.to(Grafana)
        
        CoreNode.to(Observability)
        GCP_Log.to(Observability)
        GCP_Mon.to(Observability)

    # --- Physical & Base Layer ---
    with Cluster("Physical & Base Layer"):
        Linux("Linux OS")
        Docker("Docker Engine")
        EC2("EC2 / Compute Instances")
        CloudStorage
        VPC("Virtual Private Cloud")
        
        Pod.to(Docker)
        Docker.to(Linux)
        EC2.to(Linux)
        EC2.to(VPC)
        GCP_Compute.to(EC2)
        CloudStorage.to(GCP_Storage)
        CloudStorage.to(EC2)