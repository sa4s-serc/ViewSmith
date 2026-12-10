from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.saas.alerting import PagerDuty
from diagrams.programming import Language
from diagrams.onprem import Server
from diagrams.aws.general import Client
from diagrams.onprem.network import ZooKeeper
from diagrams.onprem import Console
from diagrams.programming.flowchart import StartEnd
from diagrams.onprem import Thread

# Define Nodes
client_apps = Client("Client Apps (Krikkit, EP, Hatter)", shape="cloud", fill="#e6f7ff", border_color="#007bff", text_color="#000")
kafka_topics = Kafka("Apache Kafka", shape="database", fill="#fff3cd", border_color="#ffc107", text_color="#000")
wonko_service = Server("Wonko Service", fill="#d4edda", border_color="#28a745", text_color="#000", shape="box")
prometheus = Prometheus("Prometheus", shape="database", fill="#d1ecf1", border_color="#17a2b8", text_color="#000")
grafana = Grafana("Grafana", shape="database", fill="#fff3cd", border_color="#ffc107", text_color="#000")
pagerduty = PagerDuty("PagerDuty", shape="database", fill="#f8d7da", border_color="#dc3545", text_color="#000")
config = Console("Configuration (Atoms/Edn)", shape="terminal", fill="#f8f9fa", border_color="#6c757d", text_color="#000")
kafka_producer = Thread("Kafka Producer (wonko.producer)", fill="#e2e6ea", border_color="#6c757d", text_color="#000")
kafka_consumer = Thread("Kafka Consumer", fill="#e2e6ea", border_color="#6c757d", text_color="#000")
alert_handler = Thread("Alert Handler", fill="#e2e6ea", border_color="#6c757d", text_color="#000")
prometheus_exporter = Thread("Prometheus Exporter", fill="#e2e6ea", border_color="#6c757d", text_color="#000")
logging_service = Thread("Async Logging", fill="#e2e6ea", border_color="#6c757d", text_color="#000")
web_server = Server("Web Server (Ring/Compojure)", fill="#fff3cd", border_color="#ffc107", text_color="#000", shape="box")

# Define Edges
# Client Push to Kafka
edge1 = Edge(client_apps, kafka_topics, label="Push Data", style="dashed", arrowhead="none", direction="NORTH")
# Kafka to Wonko
edge2 = Edge(kafka_topics, wonko_service, label="Ingest Streams", style="solid", arrowhead="none", direction="SOUTH")
# Internal Processing Threads
edge3 = Edge(wonko_service, kafka_consumer, label="Consume Messages", style="solid", arrowhead="none", direction="NORTH")
edge4 = Edge(wonko_service, alert_handler, label="Detect Anomalies", style="dotted", arrowhead="none", direction="NORTH")
edge5 = Edge(wonko_service, prometheus_exporter, label="Register Metrics", style="solid", arrowhead="none", direction="NORTH")
edge6 = Edge(wonko_service, logging_service, label="Async Flush", style="dotted", arrowhead="none", direction="NORTH")
# Web Server Endpoint
edge7 = Edge(wonko_service, web_server, label="/metrics (REST)", style="solid", arrowhead="none", direction="NORTH")
# Web Server to Prometheus
edge8 = Edge(web_server, prometheus, label="Fetch Time-Series", style="solid", arrowhead="none", direction="NORTH")
# Alert Routing
edge9 = Edge(alert_handler, pagerduty, label="Trigger Incident", style="solid", arrowhead="none", direction="NORTH")
# Config Dependency
edge10 = Edge(config, wonko_service, label="Config Atoms", style="dotted", arrowhead="none", direction="SOUTH")
# ZooKeeper Dependency (for Kafka Admin)
edge11 = Edge(ZooKeeper("ZooKeeper", fill="#f8f9fa", border_color="#6c757d", text_color="#000", shape="cylinder"), kafka_topics, label="Admin/Management", style="dashed", arrowhead="none", direction="SOUTH")

# Define Diagram
diagram = Box("Wonko Architecture: Push-Based Event Aggregation", width="14", height="12")
diagram.add_node(client_apps)
diagram.add_node(kafka_topics)
diagram.add_node(wonko_service)
diagram.add_node(prometheus)
diagram.add_node(grafana)
diagram.add_node(pagerduty)
diagram.add_node(config)
diagram.add_node(kafka_producer)
diagram.add_node(kafka_consumer)
diagram.add_node(alert_handler)
diagram.add_node(prometheus_exporter)
diagram.add_node(logging_service)
diagram.add_node(web_server)
diagram.add_node(ZooKeeper)

diagram.add_edge(edge1)
diagram.add_edge(edge2)
diagram.add_edge(edge3)
diagram.add_edge(edge4)
diagram.add_edge(edge5)
diagram.add_edge(edge6)
diagram.add_edge(edge7)
diagram.add_edge(edge8)
diagram.add_edge(edge9)
diagram.add_edge(edge10)
diagram.add_edge(edge11)

# Render
diagram.render("wonko_arch_view.svg")