from diagrams import Diagram, Cluster, Edge
from diagrams.programming.framework import Angular, Spring
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import Elasticsearch
from diagrams.k8s.controlplane import API
from diagrams.onprem.vcs import Github
from diagrams.programming.language import Python, Java, TypeScript
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.network import HTTPS, DNS
from diagrams.onprem.iac import Dockerfile
from diagrams.onprem.workflow import Airflow
from diagrams.onprem.inmemory import Redis
from diagrams.generic.os import Alpine, Ubuntu
from diagrams.saas.social import Twitter
from diagrams.onprem.iot import MQTT
from diagrams.programming.language import JavaScript

with Diagram("TweetMap Real-Time Data Pipeline Architecture", show=False, direction="TB"):
    # --- Client & Presentation Layer ---
    with Cluster("Presentation Layer"):
        Angular("Angular 11 Frontend") << Angular
        GoogleMaps("Google Maps API") << Airflow
        Header("Navigation Component") << Airflow
    
    # --- API & Serving Layer ---
    with Cluster("API & Serving Layer"):
        SpringBoot("Spring Boot REST API") << Spring
        MapStruct("MapStruct Converters") << Airflow
        DTOs("Domain DTOs") << Airflow
        EsRepo("Elasticsearch Repository") << Airflow
        Swagger("OpenAPI Documentation") << Airflow

    # --- Ingestion Layer ---
    with Cluster("Data Ingestion Layer"):
        TweetCollector("Tweet Collector Service") << Python
        KafkaSink("Kafka Producer") << Python
        TwitterAPI("Twitter Streaming API") << Twitter
        MQTT("MQTT Broker") << MQTT

    # --- Stream Processing Layer ---
    with Cluster("Stream Processing Layer"):
        FlinkProcessor("Flink Stream Processor") << Airflow
        KafkaConsumer("Kafka Consumer") << Airflow
        TweetDomain("Tweet Domain Model") << Airflow
        GeoPoint("GeoPoint Enrichment") << Airflow
        FilterLogic("Data Filtering") << Airflow
        ESWriter("Elasticsearch Sink") << Airflow
        RedisCache("Session Cache") << Redis

    # --- Data Storage ---
    with Cluster("Data Storage & Analytics"):
        Elasticsearch("Elasticsearch Cluster") << Elasticsearch
        IndexTemplates("Index Templates") << Airflow

    # --- Infrastructure & DevOps ---
    with Cluster("Infrastructure & DevOps"):
        Kubernetes("Kubernetes Cluster") << API
        DockerCollector("Collector Docker") << Dockerfile
        DockerProcessor("Processor Docker") << Dockerfile
        AlpineOS("OpenJDK 16 Alpine") << Alpine
        UbuntuOS("Ubuntu Server") << Ubuntu
        Jenkins("CI/CD Pipeline") << Airflow
        Prometheus("Prometheus Monitoring") << Prometheus
        Grafana("Grafana Dashboard") << Airflow

    # --- Data Flow Connections ---
    # User Interaction
    Angular >> GoogleMaps
    Angular >> SpringBoot
    GoogleMaps >> SpringBoot
    
    # API to Processing
    SpringBoot >> Kafka
    SpringBoot >> Elasticsearch
    
    # Ingestion to Processing
    TwitterAPI >> TweetCollector
    MQTT >> TweetCollector
    TweetCollector >> KafkaSink
    KafkaSink >> Kafka
    
    # Processing Pipeline
    Kafka >> KafkaConsumer
    KafkaConsumer >> FlinkProcessor
    FlinkProcessor >> TweetDomain
    TweetDomain >> GeoPoint
    GeoPoint >> FilterLogic
    FilterLogic >> ESWriter
    ESWriter >> Elasticsearch
    
    # Monitoring & Feedback
    Prometheus >> FlinkProcessor
    Prometheus >> Elasticsearch
    Elasticsearch >> Prometheus
    
    # Infrastructure Deployment
    Jenkins >> DockerCollector
    Jenkins >> DockerProcessor
    DockerCollector >> AlpineOS
    DockerProcessor >> UbuntuOS
    AlpineOS >> Kubernetes
    UbuntuOS >> Kubernetes
    Kubernetes >> FlinkProcessor
    Kubernetes >> Elasticsearch
    Kubernetes >> SpringBoot
    Kubernetes >> Angular

    # Styling & Labels
    SpringBoot = SpringBoot("Spring Boot API Server")
    Angular = Angular("Angular 11 SPA")
    FlinkProcessor = FlinkProcessor("Flink Stream Processor")
    Kafka = Kafka("Apache Kafka")
    Elasticsearch = Elasticsearch("Elasticsearch Store")
    TweetCollector = TweetCollector("Tweet Collector")
    TwitterAPI = TwitterAPI("Twitter API")
    Kubernetes = Kubernetes("Kubernetes Orchestrator")
    Prometheus = Prometheus("Monitoring & Alerting")
    Jenkins = Jenkins("CI/CD (Jenkins)")
    Dockerfile = Dockerfile("Dockerfile")
    AlpineOS = AlpineOS("Alpine Linux")
    UbuntuOS = UbuntuOS("Ubuntu Linux")
    MapStruct = MapStruct("MapStruct (Mapper)")
    DTOs = DTOs("API DTOs")
    EsRepo = EsRepo("EsOperationRepository")
    Swagger = Swagger("Swagger UI")
    Header = Header("Header Component")
    GoogleMaps = GoogleMaps("Google Maps Visualization")
    RedisCache = RedisCache("Redis Cache")
    FilterLogic = FilterLogic("Filter & Enrich")
    ESWriter = ESWriter("ES Sink")
    KafkaConsumer = KafkaConsumer("Kafka Source")
    TweetDomain = TweetDomain("Tweet Entity")
    GeoPoint = GeoPoint("Geo Encoding")
    IndexTemplates = IndexTemplates("Index Templates")
    MQTT = MQTT("MQTT Broker")