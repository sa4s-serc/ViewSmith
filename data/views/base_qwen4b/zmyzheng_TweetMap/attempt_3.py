from diagrams import Cloud, Node, Box, Edge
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
from diagrams.aws.network import ApplicationLoadBalancer

# Define Node Styles
def create_node(name, description, fill_color, label_color="#FFFFFF", shape="box"):
    return Node(name, description, fill=fill_color, size="medium", shape=shape, label_color=label_color)

# Define Components
k8s_cluster = K8S("Kubernetes Cluster", fill="#263238", label_color="#FFFFFF")
twitter_stream = Cloud("Twitter Streaming API", fill="#1DA1F2", label_color="#FFFFFF")
tweet_collector = Node("tweet-collector", "Java (Hosebird)", fill="#76b900", label_color="#FFFFFF", shape="server")
kafka_cluster = Node("Kafka", "Message Broker", fill="#2c3e50", label_color="#FFFFFF", shape="cloud")
flink_processor = Node("flink-processor", "Apache Flink", fill="#e74c3c", label_color="#FFFFFF", shape="box")
es_cluster = Node("Elasticsearch", "Analytics & Storage", fill="#007bff", label_color="#FFFFFF", shape="cloud")
rest_api_server = Node("rest-api-server", "Spring Boot", fill="#3498db", label_color="#FFFFFF", shape="server")
frontend_app = Node("tweet-map-frontend", "Angular (v11+)", fill="#f39c12", label_color="#FFFFFF", shape="box")
monitoring_stack = Node("Kibana/Prometheus", "Monitoring & Logging", fill="#e67e22", label_color="#FFFFFF", shape="box")
api_gateway = Node("K8s Ingress", "API Gateway", fill="#7f8c8d", label_color="#FFFFFF", shape="box")

# Layout Setup
diagram = "zmyzheng_TweetMap Architecture"

# Add Nodes
diagram += twitter_stream
diagram += k8s_cluster
diagram += kafka_cluster
diagram += es_cluster
diagram += monitoring_stack
diagram += api_gateway

# Add Components inside Kubernetes (Nested in K8S for visual grouping)
# Note: In diagrams library, we can't directly put nodes inside another node's canvas easily without custom shapes.
# We will place them spatially and use the K8S shape as the overarching container context.
diagram += tweet_collector
diagram += flink_processor
diagram += rest_api_server
diagram += frontend_app
diagram += es_cluster # Reusing ES node for the cluster inside K8S context
diagram += kafka_cluster # Reusing Kafka node for the cluster inside K8S context

# Draw Connections (Edges)
# 1. Twitter -> Collector
diagram += Edge(twitter_stream, tweet_collector, label="Real-time Ingestion", style="solid")

# 2. Collector -> Kafka
diagram += Edge(tweet_collector, kafka_cluster, label="Publish Events", style="dashed")

# 3. Kafka -> Flink
diagram += Edge(kafka_cluster, flink_processor, label="Consume Events", style="solid")

# 4. Flink -> Elasticsearch
diagram += Edge(flink_processor, es_cluster, label="Write Indexed Data", style="solid")

# 5. Elasticsearch -> REST API
diagram += Edge(es_cluster, rest_api_server, label="Query/Aggregation", style="dashed")

# 6. REST API -> Frontend
diagram += Edge(rest_api_server, frontend_app, label="REST API Response", style="solid")

# 7. Frontend -> API (Request)
diagram += Edge(frontend_app, rest_api_server, label="API Requests", style="solid")

# 8. Ingress -> REST API
diagram += Edge(api_gateway, rest_api_server, label="Route Traffic", style="solid")

# 9. Ingress -> Frontend
diagram += Edge(api_gateway, frontend_app, label="Serve Static/Proxy", style="solid")

# 10. Monitoring -> All Services (Feedback Loop)
diagram += Edge(monitoring_stack, tweet_collector, label="Logs/Metrics", style="dashed", direction="backward")
diagram += Edge(monitoring_stack, flink_processor, label="Logs/Metrics", style="dashed", direction="backward")
diagram += Edge(monitoring_stack, rest_api_server, label="Logs/Metrics", style="dashed", direction="backward")
diagram += Edge(monitoring_stack, frontend_app, label="Logs/Metrics", style="dashed", direction="backward")
diagram += Edge(monitoring_stack, kafka_cluster, label="Logs/Metrics", style="dashed", direction="backward")

# Add Legend/Annotations
diagram += "Kubernetes Orchestrates: tweet-collector, flink-processor, rest-api-server"
diagram += "Event-Driven Flow: Twitter -> Kafka -> Flink -> ES"
diagram += "CQRS Pattern: Write (Flink) vs Read (ES -> API)"
diagram += "Technology Stack: Java, Flink, Spring Boot, Angular, Kafka, Elasticsearch"

# Finalize Diagram
diagram += " "