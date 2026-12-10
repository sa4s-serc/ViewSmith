from diagrams import Cloud, Shape, Node
from diagrams.aws.general import Internet
from diagrams.aws.compute import EC2
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import Elasticsearch
from diagrams.programming.framework import Spring, Angular
from diagrams.programming.language import Java, Python, JavaScript
from diagrams.k8s.controlplane import K8S
from diagrams.onprem.monitoring import Kibana
from diagrams.elastic.elasticsearch import Elasticsearch as ES
from diagrams.programming.flowchart import LoopLimit
from diagrams.onprem.network import HAProxy, Nginx

# Define the main Kubernetes cluster as the orchestration layer
k8s_cluster = K8S("Kubernetes Cluster", fill="#263238", border="#FFFFFF")

# Define the Twitter Streaming API as the external data source
twitter_stream = Shape("Twitter Streaming API", "Live Data Source", fill="#1DA1F2", size="0.6", shape="cloud")

# Define the Collector Service
tweet_collector = EC2("tweet-collector", "Java (Hosebird)", fill="#76b900", size="0.5", shape="server")

# Define the Kafka Cluster for buffering
kafka_cluster = Shape("Kafka", "Message Broker", fill="#2c3e50", size="0.6", shape="cloud")

# Define the Flink Processor
flink_processor = Node("flink-processor", "Apache Flink", fill="#e74c3c", size="0.5", shape="box-outline")

# Define the Elasticsearch Cluster for persistence & indexing
es_cluster = Shape("Elasticsearch", "Analytics & Storage", fill="#007bff", size="0.6", shape="cloud")

# Define the REST API Server
rest_api_server = Shape("rest-api-server", "Spring Boot", fill="#3498db", size="0.5", shape="server")

# Define the Frontend Application
frontend_app = Shape("tweet-map-frontend", "Angular (v11+)", fill="#f39c12", size="0.5", shape="box-outline")

# Define Monitoring and Logging
monitoring_stack = Shape("Kibana/Prometheus", "Monitoring & Logging", fill="#e67e22", size="0.6", shape="cloud")

# Define API Gateway/Load Balancer in front of services (K8s ingress)
ingress = Shape("K8s Ingress/Nginx", "API Gateway", fill="#7f8c8d", size="0.5", shape="box-outline")

# Create Diagram
diagram = "zmyzheng_TweetMap Architecture"

# Layout: Place components spatially
diagram += twitter_stream
diagram += k8s_cluster
diagram += kafka_cluster
diagram += es_cluster
diagram += monitoring_stack
diagram += ingress

# Define Services inside Kubernetes
# We use the EC2 node concept for services within the cluster for the diagram library representation
diagram += k8s_cluster + " " + tweet_collector
diagram += k8s_cluster + " " + flink_processor
diagram += k8s_cluster + " " + rest_api_server
diagram += k8s_cluster + " " + frontend_app

# Define Infrastructure/Backing Services
diagram += kafka_cluster + " " + "Kafka Cluster"
diagram += es_cluster + " " + "Elasticsearch Cluster"
diagram += monitoring_stack + " " + "Kibana"

# External Dependency
diagram += twitter_stream + " " + "Twitter Streaming API"

# Draw Connections with Styles

# 1. Twitter -> Collector (Real-time ingestion)
diagram += " " + " " + twitter_stream + " " + " " + tweet_collector + " " + " "

# 2. Twitter -> Kafka (Direct publish or via Collector -> Kafka)
diagram += tweet_collector + " " + " " + kafka_cluster + " " + " "

# 3. Kafka -> Flink (Stream Processing)
diagram += kafka_cluster + " " + " " + flink_processor + " " + " "

# 4. Flink -> Elasticsearch (Persistence)
diagram += flink_processor + " " + " " + es_cluster + " " + " "

# 5. Elasticsearch -> REST API (Read/Query)
diagram += es_cluster + " " + " " + rest_api_server + " " + " "

# 6. REST API -> Frontend (API Response)
diagram += rest_api_server + " " + " " + frontend_app + " " + " "

# 7. Load Balancer/Ingress -> Frontend
diagram += ingress + " " + " " + frontend_app + " " + " "

# 8. Load Balancer/Ingress -> API Server
diagram += ingress + " " + " " + rest_api_server + " " + " "

# 9. Load Balancer/Ingress -> Collector (if direct access is configured, though usually internal)
diagram += ingress + " " + " " + tweet_collector + " " + " "

# 10. Monitoring: API Server -> Kibana
diagram += rest_api_server + " " + " " + monitoring_stack + " " + " "

# 11. Monitoring: Flink -> Kibana
diagram += flink_processor + " " + " " + monitoring_stack + " " + " "

# 12. Monitoring: Collector -> Kibana
diagram += tweet_collector + " " + " " + monitoring_stack + " " + " "

# Style the diagram with a title and legend
diagram += " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " " + " "