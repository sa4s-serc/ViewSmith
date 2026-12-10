from diagrams import Cluster, Diagram, Edge, Label
from diagrams.onprem.messaging import Kafka, RabbitMQ, MQ, WebSocket, Celery
from diagrams.onprem.inmemory import Redis, Mongo
from diagrams.onprem.database import Cassandra, MySQL, PostgreSQL, Oracle, SQLServer
from diagrams.onprem.queue import RabbitMQ as RMQ, Kafka as KAFKA
from diagrams.programming.framework import SpringBoot, NodeJS, FastAPI, Django, Flask
from diagrams.programming.language import Java, Python, JavaScript, TypeScript, SQL
from diagrams.aws.streaming import Kinesis, Firehose, Redshift
from diagrams.oci.database import AutonomousDatabase
from diagrams.onprem.compute import VM
from diagrams.onprem.iac import Docker, Kubernetes, Terraform
from diagrams.aws.compute import EC2
from diagrams.onprem.network import LoadBalancer, Firewall
from diagrams.programming.flowchart import StartEnd

diagram = Diagram("serverdevcamp_camp4_quadcore Architecture", show_labels=True)

# 1. Client Layer (Frontend)
client_cluster = Cluster("Client Layer (BTSdeck)", "React SPA")
react_app = StartEnd("React SPA")
websocket_client = WebSocket("WebSocket Client (STOMP)")
diagram += client_cluster + [react_app, websocket_client]

# 2. API Gateway & Core Backend (Java/Spring)
backend_cluster = Cluster("Backend Services (Java/Spring Cloud)", "Polyglot Microservices")
api_gateway = SpringBoot("gw2 - API Gateway")
auth_server = SpringBoot("Auth-Server")
user_activity = SpringBoot("User-Activity")
data_sending = SpringBoot("Data-Sending (WebSocket Broker)")

diagram += backend_cluster + [api_gateway, auth_server, user_activity, data_sending]

# 3. Data Engineering & Streaming (Python/Big Data)
data_cluster = Cluster("Data Processing & Streaming (Python/Spark)", "ETL & Analytics")
data_pipeline = FastAPI("DataPipeline (Python)")
spark_streaming = Python("Spark Streaming")
kafka_producer = Kafka("Kafka Producer (Tweets)")
kafka_consumer = Kafka("Kafka Consumer (Retweets)")
trend_engine = NodeJS("Trend API - Node.js")
redis_trends = Redis("Redis - Trends Cache")

diagram += data_cluster + [data_pipeline, spark_streaming, kafka_producer, kafka_consumer, trend_engine, redis_trends]

# 4. Data Storage (Polyglot Persistence)
storage_cluster = Cluster("Data Storage", "Polyglot Persistence")
cassandra_data = Cassandra("Cassandra - Master Dataset")
cassandra_history = Cassandra("Cassandra - History/Roles")
mongo_profiles = Mongo("MongoDB - User Profiles")
redis_session = Redis("Redis - Session Cache")

diagram += storage_cluster + [cassandra_data, cassandra_history, mongo_profiles, redis_session]

# Infrastructure
infra_cluster = Cluster("Infrastructure", "Compute & Container")
backend_vm = VM("VM - Backend Services")
data_vm = VM("VM - Data Processing")
container_engine = Docker("Docker Swarm")
k8s_cluster = Kubernetes("Kubernetes Cluster")

diagram += infra_cluster + [backend_vm, data_vm, container_engine, k8s_cluster]

# Connections & Data Flow

# Client to Backend
diagram += Edge(["REST/GraphQL", "WebSocket"], client_cluster, api_gateway)
diagram += Edge("WebSocket Broadcast", client_cluster, data_sending)

# Backend to Auth
diagram += Edge("JWT Validation", api_gateway, auth_server)
diagram += Edge("Auth Logic", auth_server, user_activity)

# Backend to Data Sending
diagram += Edge("WebSocket Broadcast", data_sending, client_cluster)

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
diagram += Edge("Session Store", auth_server, redis_session)
diagram += Edge("Profile Store", auth_server, mongo_profiles)

# Infrastructure
diagram += Edge("Backend Deploy", backend_vm, container_engine)
diagram += Edge("Data Deploy", data_vm, container_engine)
diagram += Edge("Orchestration", container_engine, k8s_cluster)

# Styling
diagram.options["node_style"] = "filled"
diagram.options["fillcolor"] = "#f5f5f5"
diagram.options["fontcolor"] = "black"
diagram.options["fontsize"] = "11"
diagram.render("quadcore_architecture_view")