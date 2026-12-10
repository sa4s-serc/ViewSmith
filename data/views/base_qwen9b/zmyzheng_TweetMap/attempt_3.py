from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import Elasticsearch
from diagrams.onprem.iac import Dockerfile
from diagrams.onprem.vcs import Github
from diagrams.programming.language import Java, Python
from diagrams.k8s.controlplane import Kubernetes
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.network import HTTPS, DNS
from diagrams.generic.os import Alpine, Ubuntu
from diagrams.saas.social import Twitter
from diagrams.onprem.iot import MQTT
from diagrams.programming.language import JavaScript
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.analytics import Flink

with Diagram("TweetMap Real-Time Data Pipeline Architecture", show=False, direction="TB"):
    # --- Client & Presentation Layer ---
    with Cluster("Presentation Layer (Angular 11)") as frontend:
        AngularFrontend("Angular 11 Frontend")
        GoogleMaps("Google Maps API")
        HeaderComp("Header/Nav Component")
    
    # --- API & Serving Layer ---
    with Cluster("API & Serving Layer (Spring Boot)") as api_layer:
        SpringBoot("Spring Boot REST API")
        MapStruct("MapStruct Converters")
        ApiDTOs("API DTOs")
        EsRepo("EsOperationRepository")
        SwaggerUI("OpenAPI/Swagger")
    
    # --- Ingestion Layer (Collector) ---
    with Cluster("Data Collection Layer") as collector_layer:
        TweetCollector("TweetCollector Service")
        KafkaSink("Kafka Producer")
        TwitterAPI("Twitter Streaming API")
        MQTTBroker("MQTT Broker")
        DockerCollector("Docker Image (Collector)")
    
    # --- Stream Processing Layer (Flink) ---
    with Cluster("Stream Processing Layer (Flink)") as processing_layer:
        FlinkProc("Flink Stream Processor")
        KafkaConsumer("Kafka Consumer")
        TweetDomain("Tweet Domain Model")
        GeoPointLogic("GeoPoint Enrichment")
        FilterLogic("Data Filtering")
        ESWriter("Elasticsearch Sink")
        DockerProc("Docker Image (Processor)")
    
    # --- Data Storage ---
    with Cluster("Data Storage & Analytics") as storage_layer:
        ESCluster("Elasticsearch Cluster")
        IndexTemplates("Index Templates")
        RedisCache("Redis Cache")
    
    # --- Infrastructure & DevOps ---
    with Cluster("Infrastructure & DevOps") as infra_layer:
        K8sCluster("Kubernetes Cluster")
        Jenkins("CI/CD Pipeline")
        GithubRepo("Source Code (Github)")
        Prometheus("Monitoring & Alerting")
        AlpineOS("OpenJDK 16 Alpine")
        UbuntuOS("Ubuntu Server")

    # --- Connections ---
    # User Interaction
    AngularFrontend >> HTTPS
    AngularFrontend >> SpringBoot
    GoogleMaps >> SpringBoot

    # API to Processing
    SpringBoot >> Kafka
    SpringBoot >> Elasticsearch

    # Ingestion to Processing
    TwitterAPI >> TweetCollector
    MQTTBroker >> TweetCollector
    TweetCollector >> KafkaSink
    KafkaSink >> Kafka

    # Processing Pipeline
    Kafka >> KafkaConsumer
    KafkaConsumer >> FlinkProc
    FlinkProc >> TweetDomain
    TweetDomain >> GeoPointLogic
    GeoPointLogic >> FilterLogic
    FilterLogic >> ESWriter
    ESWriter >> ESCluster

    # Infrastructure Deployment
    Jenkins >> DockerCollector
    Jenkins >> DockerProc
    GithubRepo >> Jenkins
    DockerCollector >> AlpineOS
    DockerProc >> UbuntuOS
    AlpineOS >> K8sCluster
    UbuntuOS >> K8sCluster
    K8sCluster >> FlinkProc
    K8sCluster >> SpringBoot
    K8sCluster >> ESCluster
    K8sCluster >> RedisCache

    # Monitoring
    Prometheus >> FlinkProc
    Prometheus >> ESCluster
    FlinkProc >> Prometheus
    ESCluster >> Prometheus

    # Styling
    for entity in [SpringBoot, AngularFrontend, FlinkProc, ESCluster]:
        entity = entity.fill("white")
        entity = entity.stroke("#007bff")