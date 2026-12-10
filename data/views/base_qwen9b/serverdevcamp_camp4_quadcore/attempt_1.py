from diagrams import Block, Cluster, Diagram, User
from diagrams.onprem import database, server, storage, messaging, web, queue, cloud
from diagrams.programming import language, framework
from diagrams.aws import compute, network, analytics, security
from diagrams.k8s import controlplane, network as k8s_net, compute as k8s_comp

# Define Blocks and Clusters

# Client Side
client_block = Block("Client", "User Devices & Dashboard (BTSdeck)")
client_sub = Cluster("Client Layer", [
    Block("Web Browser", "React.js App"),
    Block("WebSocket Client", "STOMP/SockJS"),
])

# Edge/Gateway Layer
gateway_cluster = Cluster("Edge & Gateway Layer", [
    Block("API Gateway", "Spring Cloud Gateway"),
    Block("Auth Service", "Spring Boot + JWT"),
    Block("Circuit Breaker", "Hystrix"),
])

# Core Microservices
services_cluster = Cluster("Core Microservices (Sieun)", [
    Block("Trend API", "Rest/GraphQL Service"),
    Block("Data Sending", "Pub/Sub Hub + WebSocket Broker"),
    Block("User Activity", "Graph & Activity Logs"),
    Block("Auth Server", "Identity & Session Mgmt"),
])

# Data Ingestion & Processing (Lambda Speed Layer)
speed_cluster = Cluster("Lambda Speed Layer (Real-time)", [
    Block("Tweepy Ingestor", "Python Script"),
    Block("Kafka Producer", "TwitterKafkaProducer"),
    Block("Apache Kafka", "Topic: Raw Tweets"),
    Block("Spark Streaming", "Stream Processor"),
    Block("Redis Cache", "In-memory Cache"),
])

# Data Storage (Lambda Batch Layer)
batch_cluster = Cluster("Lambda Batch Layer (Persistence)", [
    Block("Apache Cassandra", "Time-Series DB"),
    Block("MongoDB", "Graph Data Store"),
    Block("Apache Spark Job", "Batch Analytics"),
])

# Infrastructure & Security
infra_cluster = Cluster("Infrastructure & Security", [
    Block("SSL Termination", "Gateway"),
    Block("Rate Limiting", "Gateway Policy"),
    Block("Rate Limiting", "Redis"),
])

# Define Relationships
with Diagram("BTS Analytics Microservices Architecture", show=False, direction="TB"):
    
    # Client Connections
    client_sub >> gateway_cluster
    client_sub >> services_cluster["Data Sending"]
    
    # Gateway & Auth
    gateway_cluster >> services_cluster["Trend API"]
    gateway_cluster >> services_cluster["User Activity"]
    gateway_cluster >> services_cluster["Auth Server"]
    
    # Microservices to Data/Processing
    services_cluster["Data Sending"] >> speed_cluster["Kafka Producer"]
    services_cluster["Trend API"] >> speed_cluster["Redis Cache"]
    services_cluster["Trend API"] >> batch_cluster["Apache Cassandra"]
    services_cluster["User Activity"] >> batch_cluster["MongoDB"]
    
    # Ingestion Pipeline
    speed_cluster["Tweepy Ingestor"] >> speed_cluster["Kafka Producer"]
    speed_cluster["Kafka Producer"] >> speed_cluster["Apache Kafka"]
    speed_cluster["Apache Kafka"] >> speed_cluster["Spark Streaming"]
    
    # Processing to Storage
    speed_cluster["Spark Streaming"] >> batch_cluster["Apache Cassandra"]
    speed_cluster["Spark Streaming"] >> speed_cluster["Redis Cache"]
    
    # Feedback Loop (Batch updates Speed)
    batch_cluster["Apache Spark Job"] >> speed_cluster["Redis Cache"]
    batch_cluster["Apache Spark Job"] >> batch_cluster["Apache Cassandra"]

    # Style adjustments
    client_sub.color = "#5e72e4"
    gateway_cluster.color = "#2dce89"
    services_cluster.color = "#eb6e2f"
    speed_cluster.color = "#9c88ff"
    batch_cluster.color = "#e63946"