from diagrams import Diagram, Cluster
from diagrams.programming.framework import Angular
from diagrams.onprem.queue import Kafka
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.workflow import Flink
from diagrams.onprem.database import Elasticsearch
from diagrams.k8s.controlplane import API
from diagrams.onprem.vcs import Github
from diagrams.programming.language import Python
from diagrams.programming.framework import Spring
from diagrams.onprem.monitoring import Prometheus
from diagrams.programming.language import JavaScript
from diagrams.onprem.network import HTTPS, DNS
from diagrams.onprem.iac import Dockerfile
from diagrams.programming.language import TypeScript
from diagrams.generic.os import Alpine
from diagrams.programming.language import Java

with Diagram("TweetMap Real-Time Data Pipeline Architecture", show=False):
    with Cluster("Client Layer"):
        Angular("Angular Frontend") << Angular
        Spring("Spring Boot API Server") << Spring
        HTTPS("HTTPS Traffic") << HTTPS

    with Cluster("Data Ingestion Layer"):
        Kafka("Apache Kafka Cluster") << Kafka
        Python("Tweet Collector Service") << Python
        Dockerfile("Docker Container") << Dockerfile
        Alpine("OpenJDK 16 Alpine") << Alpine
        Github("Source Code & CI") << Github

    with Cluster("Stream Processing Layer"):
        Flink("Flink Stream Processor") << Flink
        Elasticsearch("Elasticsearch Store") << Elasticsearch
        Prometheus("Metrics & Monitoring") << Prometheus

    Spring >> HTTPS
    Angular >> HTTPS
    HTTPS >> Kafka
    Kafka >> Flink
    Flink >> Elasticsearch
    Kubernetes("Kubernetes Orchestrator") << API
    Dockerfile >> Alpine
    Alpine >> Kubernetes
    Github >> Kubernetes
    Prometheus >> Flink

    # Add explicit labels for clarity
    Spring = Spring("Spring Boot REST API")
    Angular = Angular("Angular 11 SPA")
    Flink = Flink("Flink Exactly-Once Pipeline")
    Kafka = Kafka("Kafka Message Queue")
    Elasticsearch = Elasticsearch("Elasticsearch Analytics Store")

    # Re-define edges with clearer logic if needed based on specific diagram flow
    # The above generic flow covers the main data path: Client -> API -> Kafka -> Flink -> ES
    # And Infrastructure: Github -> K8s -> Docker -> Alpine

    # Add labels to nodes for better visibility
    Spring = Spring("API Server (Spring Boot)")
    Angular = Angular("Map Visualization (Angular)")
    Kafka = Kafka("Apache Kafka")
    Flink = Flink("Flink Processor")
    Elasticsearch = Elasticsearch("Elasticsearch")
    Python = Python("Collector Service")
    API = API("Kubernetes Control Plane")
    HTTPS = HTTPS("HTTPS/REST")