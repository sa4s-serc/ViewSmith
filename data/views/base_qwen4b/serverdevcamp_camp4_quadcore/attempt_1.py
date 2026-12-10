from diagrams import Cluster, Diagram, Edge
from diagrams.aws.general import Internet
from diagrams.programming.framework import SpringBoot, React, NodeJS, Python
from diagrams.onprem.queue import Kafka, Cassandra, Redis
from diagrams.onprem.database import MongoDB
from diagrams.programming.messaging import WebSocket
from diagrams.k8s.controlplane import K8S
from diagrams.aws.database import ElasticCache
from diagrams.programming.language import Java, JavaScript
from diagrams.aws.storage import S3

diagram = Diagram("serverdevcamp_camp4_quadcore Architecture", show_labels=True)

# Client Layer
diagram += Internet()
client_cluster = Cluster("Client Layer (BTSdeck)", "BTSdeck_frontend")
react_app = React("React SPA")
react_app += "REST/GraphQL"
diagram += client_cluster + react_app

# Gateway Layer
diagram += "api_gateway"
gateway_cluster = Cluster("Gateway Layer", "Spring Cloud Gateway (gw2)")
spring_gateway = SpringBoot("gw2")
diagram += gateway_cluster + spring_gateway

# Auth Layer
auth_cluster = Cluster("Identity & Auth", "Auth-Server")
java_auth = Java("Auth-Server")
mongo_profile = MongoDB("MongoDB")
cassandra_session = Cassandra("Cassandra - Sessions")
redis_auth = Redis("Redis - Auth Cache")
diagram += auth_cluster + [java_auth, mongo_profile, cassandra_session, redis_auth]

# Business Logic Layer
business_cluster = Cluster("Business Logic Layer", "Core Services")
user_activity = Java("User-Activity")
data_sending = Java("Data-Sending (WebSocket)")
diagram += business_cluster + [user_activity, data_sending]

# Data Processing & Streaming Layer
data_processing_cluster = Cluster("Data Processing & Streaming", "Big Data & ETL")
python_data = Python("DataPipeline / DataTrendProcessing")
kafka_producer = Kafka("Kafka - Tweets")
kafka_consumer = Kafka("Kafka - Retweets")
spark_streaming = Python("Spark Streaming")
redis_trend = ElasticCache("Redis - Trends")
diagram += data_processing_cluster + [python_data, kafka_producer, kafka_consumer, spark_streaming, redis_trend]

# Storage Layer
storage_cluster = Cluster("Data Storage", "Persistent Storage")
cassandra_data = Cassandra("Cassandra - Master Dataset")
diagram += storage_cluster + cassandra_data

# Connectors and Data Flow

# Client to Gateway
diagram += Edge("REST/GraphQL", client_cluster, spring_gateway)
diagram += Edge("WebSocket", client_cluster, data_sending)

# Gateway to Services
diagram += Edge("Auth Route", spring_gateway, java_auth)
diagram += Edge("User Route", spring_gateway, user_activity)
diagram += Edge("Trend Route", spring_gateway, data_sending)

# Data Pipeline: Ingestion to Kafka
diagram += Edge("tweepy (Ingestion)", data_sending, kafka_producer)

# Kafka to Spark
diagram += Edge("Spark Streaming", kafka_producer, spark_streaming)

# Spark to Redis (Caching)
diagram += Edge("Write Results", spark_streaming, redis_trend)

# Spark to Cassandra (Archival)
diagram += Edge("Write Raw Data", spark_streaming, cassandra_data)

# Redis to Trend API (via Gateway/NodeJS)
diagram += Edge("REST (Cached)", redis_trend, spring_gateway)

# User Activity to Cassandra
diagram += Edge("User History", user_activity, cassandra_session)

# Auth to Cassandra
diagram += Edge("Session Store", java_auth, cassandra_session)

# Styling
diagram.options["node_style"] = "filled"
diagram.options["fillcolor"] = "white"
diagram.options["fontsize"] = "12"
diagram.options["fontcolor"] = "black"
diagram.render("architecture_view")