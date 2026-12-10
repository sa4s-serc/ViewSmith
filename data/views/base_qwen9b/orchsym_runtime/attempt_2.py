from diagrams import Diagram, Cluster
from diagrams.onprem.container import Docker, Container
from diagrams.onprem.database import Zookeeper
from diagrams.onprem.web import Nginx, Tomcat
from diagrams.onprem.security import Firewall, Icmp, Kerberos, Ssl
from diagrams.onprem.queue import Kafka, Rabbitmq
from diagrams.onprem.cloud import Aws, Azure, Gcp
from diagrams.onprem.network import Vpc, LoadBalancer
from diagrams.programming.language import Python, Java
from diagrams.onprem.iac import Terraform
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.generic import Box, Cylinder, Folder, Database
from diagrams import Relation

# Set diagram style
with Diagram("Apache NiFi `orchsym_runtime` Architecture", show=False, direction="TB", config={"ratio": "11"}):
    
    # === Infrastructure Layer ===
    with Cluster("Infrastructure & Deployment"):
        cloud_provider = Box("Cloud Provider (AWS/Azure/GCP)")
        terraform = Box("Terraform (IaC)")
        docker_registry = Docker("Docker Registry")
        vpc_network = Vpc("VPC / Virtual Network")
        firewall = Firewall("Security Group / Firewall")
        load_balancer = LoadBalancer("Load Balancer (Nginx/HAProxy)")

    # === Core Data Center Layer ===
    with Cluster("Apache NiFi Core Engine"):
        nifi_core = Box("NiFi Core Framework")
        nifi_processors = Box("NiFi Processors (ETL)")
        nifi_connections = Box("NiFi Connections")
        nifi_provenance = Database("Provenance Repository")
        
        # Security in Core
        ssl_ctx = Ssl("SSLContextService")
        iam_core = Box("NIAM (Internal Auth)")

    # === OrchSym Orchestration Layer ===
    with Cluster("OrchSym Orchestration Layer"):
        orchsym_bundle = Box("OrchSym NAR Bundles")
        
        sub_cluster = Cluster("OrchSym Sub-Components")
        orchsym_attributes = Box("orchsym-attributes-bundle")
        orchsym_config = Box("orchsym-config-bundle")
        orchsym_filter = Box("orchsym-filter-bundle (Calcite)")
        orchsym_udc = Box("orchsym-udc (Unified Data Context)")
        orchsym_iaa = Box("nifi-orchsym-iaa-providers")
        sub_cluster.__exit__(None, None, None)
        
        orchestration_logic = Box("Orchestration Logic Engine")
        udc_registry = Database("Schema Registry / Metadata")

    # === Data Sources & Sinks ===
    with Cluster("Data Ingestion & Transport"):
        kafka_broker = Kafka("Apache Kafka Cluster")
        rabbitmq_broker = Rabbitmq("RabbitMQ")
        cloud_storage = Box("Cloud Storage (S3/GCS/Azure Blob)")
        file_source = Box("File Systems / HDFS")
        mqtt_broker = Box("MQTT / IoT")

    # === External Integrations ===
    with Cluster("External Integrations"):
        external_tools = Box("Observability (Datadog/Splunk)")
        data_lake = Database("Data Lake (Spark/Delta)")
        enterprise_db = Database("Enterprise DB (Oracle/SQL)")

    # === CI/CD & Ops ===
    with Cluster("CI/CD & Operations"):
        jenkins = Jenkins("Jenkins / CI Pipeline")
        monitoring = Cluster("Observability Stack")
        prometheus = Prometheus("Prometheus")
        grafana = Grafana("Grafana")

    # === Relationships & Flows ===
    
    # Infrastructure to Core
    terraform >> nifi_core
    docker_registry >> nifi_core
    vpc_network >> nifi_core
    firewall >> nifi_core
    load_balancer >> nifi_core

    # Core to OrchSym
    nifi_core >> orchsym_bundle
    ssl_ctx >> nifi_core
    iam_core >> nifi_core
    
    # OrchSym Logic Flow
    orchsym_attributes >> nifi_processors
    orchsym_config >> orchestration_logic
    orchsym_filter >> orchestration_logic
    orchsym_udc >> udc_registry
    orchsym_iaa >> nifi_core

    # Data Flow (Source -> NiFi -> Sink)
    kafka_broker >> nifi_processors
    rabbitmq_broker >> nifi_processors
    cloud_storage >> nifi_processors
    file_source >> nifi_processors
    mqtt_broker >> nifi_processors
    
    nifi_processors >> data_lake
    nifi_processors >> enterprise_db

    # Observability
    nifi_core >> prometheus
    nifi_core >> grafana
    nifi_processors >> external_tools

    # CI/CD
    jenkins >> docker_registry
    jenkins >> nifi_core

    # Zookeeper for Distributed State
    zookeeper >> nifi_core
    zookeeper >> orchestration_logic