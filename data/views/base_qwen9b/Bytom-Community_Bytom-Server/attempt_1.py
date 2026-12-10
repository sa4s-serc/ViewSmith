from diagrams import Diagram, Cluster
from diagrams.onprem.client import Users
from diagrams.onprem.network import Nginx, LoadBalancer, NAT, Firewall
from diagrams.onprem.database import PostgreSQL, Redis, MongoDB
from diagrams.onprem.storage import Disk, CloudStorage
from diagrams.onprem.programming import GoServer, PythonServer
from diagrams.onprem.language import Python, Go, Java
from diagrams.onprem.infrastucture import Kubernetes, Docker, ContainerRegistry
from diagrams.onprem.security import LoadBalancer, SSL
from diagrams.onprem.cloud import GoogleCloudPlatform, AWS, Azure
from diagrams.onprem.messaging import Kafka, RabbitMQ
from diagrams.onprem.monitoring import Prometheus, Grafana, ELK
from diagrams.onprem.iac import Terraform, Ansible
from diagrams.onprem.devops import Jenkins, GitLab
from diagrams.onprem.analytics import BigQuery
from diagrams.onprem.ml import TensorFlow, PyTorch
from diagrams.onprem.iot import IoT
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.security import Vault

with Diagram("Bytom Server Architecture", show=False):
    with Cluster("Client Layer"):
        Users("End Users / Wallets").to(Nginx("Reverse Proxy / Load Balancer"))

    with Cluster("Edge & Network Layer"):
        Nginx("Nginx / HAProxy").to(Firewall("Firewall / WAF"))
        Firewall.to(NAT("NAT Gateway / Cloud NAT"))
        NAT.to(LoadBalancer("Internal Load Balancer"))

    with Cluster("Application Layer"):
        with Cluster("Bytom Node Cluster"):
            GoServer("Bytom Core Node (Go)").to(Python("i18n Engine"))
            GoServer("Bytom Core Node (Go)").to(Python("VM Interpreter"))
            GoServer("Bytom Core Node (Go)").to(GoServer("Transaction Builder"))
            GoServer("Bytom Core Node (Go)").to(GoServer("Consensus Engine"))
            GoServer("Bytom Core Node (Go)").to(GoServer("P2P Reactor"))
            
            GoServer("Bytom Core Node (Go)").to(Python("Gonum Numerics"))
            GoServer("Bytom Core Node (Go)").to(Python("Crypto Primitives"))
            GoServer("Bytom Core Node (Go)").to(Python("HSM Interface"))

        with Cluster("State & Data Layer"):
            GoServer("Bytom Core Node (Go)").to(Redis("LRU Cache"))
            GoServer("Bytom Core Node (Go)").to(PostgreSQL("UTXO Index / Metadata"))
            GoServer("Bytom Core Node (Go)").to(MongoDB("Logs / Analytics"))
            GoServer("Bytom Core Node (Go)").to(Disk("LevelDB Storage"))
            GoServer("Bytom Core Node (Go)").to(CloudStorage("Vendor Dependencies"))

        with Cluster("External Integrations"):
            GoServer("Bytom Core Node (Go)").to(GoogleCloudPlatform("GCP Observability"))
            GoServer("Bytom Core Node (Go)").to(GoogleCloudPlatform("GCP DLP"))
            GoServer("Bytom Core Node (Go)").to(GoogleCloudPlatform("GCP AI/ML"))
            GoServer("Bytom Core Node (Go)").to(AWS("AWS Services"))
            GoServer("Bytom Core Node (Go)").to(Azure("Azure Services"))

    with Cluster("Communication & Messaging"):
        GoServer("Bytom Core Node (Go)").to(Kafka("Event Bus"))
        GoServer("Bytom Core Node (Go)").to(RabbitMQ("Queue Manager"))
        GoServer("Bytom Core Node (Go)").to(GoogleCloudPlatform("Pub/Sub"))

    with Cluster("Observability & Monitoring"):
        GoServer("Bytom Core Node (Go)").to(Prometheus("Metrics"))
        Prometheus.to(Grafana("Dashboards"))
        GoServer("Bytom Core Node (Go)").to(ELK("Logs"))
        GoServer("Bytom Core Node (Go)").to(SSL("TLS Encryption"))

    with Cluster("Infrastructure & DevOps"):
        with Cluster("Deployment Pipeline"):
            GitLab("Git Repository").to(Jenkins("CI/CD"))
            Jenkins.to(Terraform("Infrastructure as Code"))
            Terraform.to(Kubernetes("Orchestration"))
            Kubernetes.to(Docker("Containers"))
            Docker.to(ContainerRegistry("Registry"))
            Ansible.to(Kubernetes)

        with Cluster("Data Pipeline"):
            GoServer("Bytom Core Node (Go)").to(Airflow("Workflow Orchestration"))
            GoServer("Bytom Core Node (Go)").to(BigQuery("Analytics"))

    with Cluster("Machine Learning & Specialized Logic"):
        GoServer("Bytom Core Node (Go)").to(TensorFlow("ML Models"))
        GoServer("Bytom Core Node (Go)").to(PyTorch("Deep Learning"))
        GoServer("Bytom Core Node (Go)").to(IoT("Hardware Sensors"))
        GoServer("Bytom Core Node (Go)").to(Vault("Secrets Management"))

    Users.show()
    Nginx.show()
    Firewall.show()
    NAT.show()
    LoadBalancer.show()
    GoServer.show()
    Redis.show()
    PostgreSQL.show()
    MongoDB.show()
    Disk.show()
    CloudStorage.show()
    Python.show()
    Java.show()
    GoogleCloudPlatform.show()
    AWS.show()
    Azure.show()
    Kafka.show()
    RabbitMQ.show()
    Prometheus.show()
    Grafana.show()
    ELK.show()
    SSL.show()
    Terraform.show()
    Ansible.show()
    Kubernetes.show()
    Docker.show()
    ContainerRegistry.show()
    Jenkins.show()
    GitLab.show()
    Airflow.show()
    BigQuery.show()
    TensorFlow.show()
    PyTorch.show()
    IoT.show()
    Vault.show()