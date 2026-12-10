from diagrams import Cluster, Diagram, Edge
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import Cassandra, Redis, MongoDB
from diagrams.programming.framework import SpringBoot, NodeJS, React, FastAPI
from diagrams.onprem.messaging import WebSocket
from diagrams.programming.language import Python, Java, JavaScript
from diagrams.aws.streaming import Kinesis
from diagrams.onprem.compute import VM
from diagrams.onprem.iac import Docker

diagram = Diagram("serverdevcamp_camp4_quadcore Architecture", show_labels=True)

# 1. Client Layer (Frontend)
client_layer = Cluster("Client Layer (BTSdeck Frontend)", "React SPA")
react_frontend = React("React SPA")
websocket_client = WebSocket("WebSocket Client (STOMP)")
diagram += client_layer + [react_frontend, websocket_client]

# 2. API Gateway & Core Backend (Java/Spring)
backend_layer = Cluster("Backend Services (Java/Spring Cloud)", "Polyglot Microservices")
api_gateway = SpringBoot("gw2 - API Gateway")
auth_server = SpringBoot("Auth-Server")
user_activity = SpringBoot("User-Activity")
data_sending = SpringBoot("Data-Sending (WebSocket Broker)")

diagram += backend_layer + [api_gateway, auth_server, user_activity, data_sending]

# 3. Data Engineering & Streaming (Python/Big Data)
data_layer = Cluster("Data Processing & Streaming (Python/Spark)", "ETL & Analytics")
data_pipeline = Python("DataPipeline")
spark_streaming = Python("Spark Streaming")
kafka_producer = Kafka("Kafka Producer (Tweets)")
kafka_consumer = Kafka("Kafka Consumer (Retweets)")
trend_engine = FastAPI("Trend API - Node.js")
redis_trends = Redis("Redis - Trends Cache")
kinesis_stream = Kinesis("Kinesis - Data Flow")

diagram += data_layer + [data_pipeline, spark_streaming, kafka_producer, kafka_consumer, trend_engine, redis_trends, kinesis_stream]

# 4. Data Storage (Polyglot Persistence)
storage_layer = Cluster("Data Storage", "Polyglot Persistence")
cassandra_data = Cassandra("Cassandra - Master Dataset")
cassandra_history = Cassandra("Cassandra - History/Roles")
mongo_profiles = MongoDB("MongoDB - User Profiles")
redis_cache = Redis("Redis - Session Cache")

diagram += storage_layer + [cassandra_data, cassandra_history, mongo_profiles, redis_cache]

# Infrastructure (VMs & Docker)
infra_layer = Cluster("Infrastructure", "Compute & Container")
backend_vm = VM("VM - Backend Services")
data_vm = VM("VM - Data Processing")
container_engine = Docker("Docker Swarm")

diagram += infra_layer + [backend_vm, data_vm, container_engine]

# Connections & Data Flow

# Client to Backend
diagram += Edge("REST/GraphQL", client_layer, api_gateway)
diagram += Edge("WebSocket", client_layer, data_sending)

# Backend to Auth
diagram += Edge("JWT Validation", api_gateway, auth_server)
diagram += Edge("Auth Logic", auth_server, user_activity)

# Backend to Data Sending
diagram += Edge("WebSocket Broadcast", data_sending, client_layer)

# Data Pipeline Flow
diagram += Edge("tweepy Ingestion", data_sending, kafka_producer)
diagram += Edge("Data Pipeline (Write)", data_pipeline, kafka_producer)
diagram += Edge("Data Pipeline (Archive)", data_pipeline, cassandra_data)
diagram += Edge("Spark Streaming", kafka_producer, spark_streaming)
diagram += Edge("Spark -> Redis", spark_streaming, redis_trends)
diagram += Edge("Spark -> Cassandra", spark_streaming, cassandra_history)
diagram += Edge("Trend API (Node.js)", redis_trends, trend_engine)

# Storage Layer Connections
diagram += Edge("User History", user_activity, cassandra_history)
diagram += Edge("Session Store", auth_server, redis_cache)
diagram += Edge("Profile Store", auth_server, mongo_profiles)

# Infrastructure
diagram += Edge("Backend Deploy", backend_vm, container_engine)
diagram += Edge("Data Deploy", data_vm, container_engine)

# Styling
diagram.options["node_style"] = "filled"
diagram.options["fillcolor"] = "#f5f5f5"
diagram.options["fontcolor"] = "black"
diagram.options["fontsize"] = "11"
diagram.render("quadcore_architecture_view")