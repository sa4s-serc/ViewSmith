from diagrams import Diagram, Cluster, EdgeStyle
from diagrams.aws.compute import EC2, Lambda, Container
from diagrams.aws.database import DynamoDB, RDS
from diagrams.aws.network import VPC, ELB, Route53, CloudFront
from diagrams.aws.security import IAM, WAF
from diagrams.aws.storage import S3
from diagrams.aws.monitoring import CloudWatch, XRay
from diagrams.aws.ml import SageMaker
from diagrams.onprem.security import Firewall, SSL
from diagrams.onprem.network import Nginx, Docker
from diagrams.onprem.database import Redis, LevelDB
from diagrams.onprem.programming import GoServer, PythonServer
from diagrams.onprem.infrastucture import Kubernetes
from diagrams.onprem.iac import Terraform, Ansible
from diagrams.onprem.devops import Jenkins, GitLab
from diagrams.onprem.analytics import Prometheus, Grafana, ELK
from diagrams.onprem.cloud import GoogleCloudPlatform
from diagrams.programming.language import Go, Python
from diagrams.generic.os import Linux
from diagrams.programming.framework import FastAPI
from diagrams.programming.runtime import Docker
from diagrams.k8s.compute import Pod
from diagrams.k8s.network import Service
from diagrams.k8s.storage import PersistentVolume
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.ci import GitHubActions

# Define edge styles for different types of connections
normal_style = EdgeStyle()
api_style = EdgeStyle()
data_style = EdgeStyle()
cloud_style = EdgeStyle()

with Diagram("Bytom Server Architecture", show=False, direction="TB", ratio="compress"):
    
    # --- Client & Edge Layer ---
    with Cluster("Client & Edge Layer"):
        WebClients("Web Clients / Wallets").to(ELB("Load Balancer (GCP/AWS)"))
        ELB.to(CloudFront("CloudFront CDN"))
        CloudFront.to(Nginx("Nginx / HAProxy"))
        Nginx.to(FastAPI("API Gateway"))
        
        # Security Layer
        WAF("WAF / Firewall").to(Firewall("Internal Firewall"))
        SSL("TLS Termination").to(Nginx)
        IAM("IAM Identity Management").to(WebClients)
        Route53("DNS / Route53").to(ELB)

    # --- Core Application Layer (Bytom Node) ---
    with Cluster("Core Application Layer"):
        with Cluster("Bytom Core Node (Go)"):
            CoreNode("Bytom Core Node (Go)")
            # Internal Components of the Node
            CoreNode.to(PythonServer("Stack-Based VM"))
            CoreNode.to(PythonServer("I18n Engine (Gonum)"))
            CoreNode.to(PythonServer("Crypto Primitives"))
            CoreNode.to(PythonServer("HSM Interface"))
            CoreNode.to(PythonServer("Transaction Builder"))
            CoreNode.to(PythonServer("Consensus Engine"))
            CoreNode.to(PythonServer("P2P Reactor"))
            
            # Data Persistence within Node Context
            CoreNode.to(Redis("LRU Cache"))
            CoreNode.to(LevelDB("LevelDB Storage"))
            CoreNode.to(DynamoDB("UTXO Index / Metadata"))
            
        with Cluster("Infrastructure Orchestration"):
            Kubernetes("Kubernetes Cluster")
            Pod("Bytom Node Pod").to(Kubernetes)
            Service("Internal Services").to(Kubernetes)
            PersistentVolume("Persistent Volumes").to(Kubernetes)
            
            # Deployment Pipeline
            GitHubActions("GitHub Actions / CI/CD")
            Jenkins("Jenkins / Build Server")
            Terraform("Infrastructure as Code (Terraform)")
            Ansible("Configuration Management")
            
            GitHubActions.to(Jenkins)
            Jenkins.to(Terraform)
            Terraform.to(Kubernetes)
            Ansible.to(Kubernetes)

    # --- External Integrations (GCP & AI/ML) ---
    with Cluster("External Integrations"):
        with Cluster("Google Cloud Platform (GCP)"):
            GCPCompute("GCP Compute Engine / GKE")
            GCPStorage("GCP Cloud Storage")
            GCPLogging("Cloud Logging")
            GCPMonitoring("Cloud Monitoring")
            GCPCloudDLP("Cloud DLP (PII Scanning)")
            GCPVertexAI("Vertex AI / ML APIs")
            GCPSpeechToText("Speech-to-Text")
            GCPVision("Vision API")
            
        with Cluster("Observability"):
            CloudWatch("CloudWatch Metrics")
            XRay("AWS X-Ray Tracing")
            Prometheus("Prometheus Metrics")
            Grafana("Grafana Dashboards")
            ELK("ELK Stack (Logs)")
            
        # Connections between Core and External
        CoreNode.to(GCPCompute)
        CoreNode.to(GCPLogging)
        CoreNode.to(GCPMonitoring)
        CoreNode.to(GCPCloudDLP)
        CoreNode.to(GCPVertexAI)
        CoreNode.to(GCPSpeechToText)
        CoreNode.to(GCPVision)
        
        # Observability Ingestion
        CoreNode.to(CloudWatch)
        CoreNode.to(XRay)
        CoreNode.to(Prometheus)
        CoreNode.to(ELK)

    # --- Messaging & Async Layer ---
    with Cluster("Messaging & Async Layer"):
        Kafka("Kafka Event Bus")
        RabbitMQ("RabbitMQ Queue")
        CoreNode.to(Kafka)
        CoreNode.to(RabbitMQ)
        Kafka.to(GCPCompute) # Pub/Sub integration via GCP
        RabbitMQ.to(GCPCompute)

    # --- Physical Infrastructure ---
    with Cluster("Infrastructure Layer"):
        Linux("Linux OS")
        Docker("Docker Engine")
        EC2("EC2 Instances")
        S3("S3 Backup / Archives")
        VPC("Virtual Private Cloud")
        
        Kubernetes.to(Docker)
        Docker.to(EC2)
        EC2.to(Linux)
        EC2.to(VPC)
        CoreNode.to(S3)

# Explicitly show nodes to ensure visibility
WebClients.show()
CoreNode.show()
Kubernetes.show()
GCPCompute.show()
GitHubActions.show()
Kafka.show()