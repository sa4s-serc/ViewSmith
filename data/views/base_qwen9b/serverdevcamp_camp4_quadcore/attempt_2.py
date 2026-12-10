from diagrams import Cluster, Diagram, User
from diagrams.onprem import database, messaging, queue
from diagrams.programming import language, framework, runtime
from diagrams.aws import compute, storage, security
from diagrams.generic import cloud
from diagrams.onprem import server, network

# Define Diagram
with Diagram(
    "BTS Analytics Microservices Architecture",
    show=False,
    direction="TB",
    comment="""
    This diagram visualizes the Lambda Architecture of the BTS Analytics platform.
    It highlights the separation between the Speed Layer (Real-time: Kafka, Spark Streaming, Redis)
    and the Batch Layer (Historical: Cassandra, Spark Batch), unified by a Serving Layer.
    """
):
    # --- Client Layer ---
    client_cluster = Cluster("Client Layer (BTSdeck)", color="#5e72e4", style="filled")
    with client_cluster:
        react_app = User("React Dashboard", "BTSdeck SPA")
        websocket_client = Server("WebSocket Client", "STOMP/SockJS")
    
    # --- Edge & Gateway Layer ---
    gateway_cluster = Cluster("Edge & Gateway Layer", color="#2dce89", style="filled")
    with gateway_cluster:
        api_gateway = Server("API Gateway", "Spring Cloud Gateway")
        auth_service = Server("Auth Service", "Spring Boot + JWT")
        circuit_breaker = Server("Circuit Breaker", "Hystrix")
    
    # --- Core Microservices (Sieun) ---
    services_cluster = Cluster("Core Microservices (Sieun)", color="#eb6e2f", style="filled")
    with services_cluster:
        trend_api = Server("Trend API", "Rest/GraphQL")
        data_sending = Server("Data Sending", "Pub/Sub + WebSocket Broker")
        user_activity = Server("User Activity", "Graph & Logs")
        auth_server = Server("Auth Server", "Identity & Session")
    
    # --- Ingestion (Lambda Speed Layer) ---
    speed_layer = Cluster("Lambda Speed Layer (Real-time)", color="#9c88ff", style="filled")
    with speed_layer:
        tweepy_ingest = Runtime("Tweepy Ingestor", "Python Script")
        kafka_producer = Runtime("Kafka Producer", "TwitterKafkaProducer")
        apache_kafka = queue("Apache Kafka", "Topic: Raw Tweets")
        spark_streaming = Runtime("Spark Streaming", "Stream Processor")
        redis_cache = Database("Redis", "In-memory Cache")
    
    # --- Storage & Analytics (Lambda Batch Layer) ---
    batch_layer = Cluster("Lambda Batch Layer (Persistence/Analytics)", color="#e63946", style="filled")
    with batch_layer:
        cassandra = database("Apache Cassandra", "Time-Series DB")
        mongodb = database("MongoDB", "Graph Data Store")
        spark_batch = Runtime("Spark Batch Job", "Analytics Engine")
    
    # --- Infrastructure & Security ---
    infra_cluster = Cluster("Infrastructure & Security", color="#333333", style="filled")
    with infra_cluster:
        ssl_term = Server("SSL Termination", "Gateway Policy")
        rate_limit = Server("Rate Limiter", "Redis/Gateway")
    
    # --- Connections ---
    
    # Client -> Edge
    react_app >> api_gateway
    websocket_client >> data_sending
    
    # Edge -> Core Services
    api_gateway >> trend_api
    api_gateway >> user_activity
    api_gateway >> auth_service
    
    # Core Services -> Ingestion/Storage
    data_sending >> kafka_producer
    data_sending >> websocket_client  # Push notifications
    
    trend_api >> redis_cache  # Cache hits for trends
    trend_api >> cassandra    # Fallback/Write
    
    user_activity >> mongodb  # Graph data
    
    # Ingestion Pipeline
    tweepy_ingest >> kafka_producer
    kafka_producer >> apache_kafka
    apache_kafka >> spark_streaming
    
    # Analytics Pipeline
    spark_streaming >> redis_cache  # Update live cache
    spark_streaming >> cassandra    # Persist processed data
    
    # Batch Feedback Loop
    spark_batch >> redis_cache   # Periodic refresh
    spark_batch >> cassandra     # Historical aggregation
    
    # Security & Infra Wrapping
    ssl_term >> api_gateway
    rate_limit >> api_gateway
    rate_limit >> data_sending