from diagrams import Cloud, Generic, Box, Edge
from diagrams.aws.general import Client
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.saas.alerting import PagerDuty
from diagrams.onprem import Server
from diagrams.programming import Language

# Define Nodes
client_node = Client("Client Applications (Krikkit, EP, Hatter)", shape="cloud", fill="#e6f7ff", border_color="#007bff", text_color="#000")
kafka_node = Kafka("Apache Kafka", shape="database", fill="#fff3cd", border_color="#ffc107", text_color="#000")
wonko_node = Server("Wonko Service (Clojure)", fill="#d4edda", border_color="#28a745", text_color="#000")
prometheus_node = Prometheus("Prometheus", shape="database", fill="#d1ecf1", border_color="#17a2b8", text_color="#000")
grafana_node = Grafana("Grafana", shape="database", fill="#fff3cd", border_color="#ffc107", text_color="#000")
pagerduty_node = PagerDuty("PagerDuty", shape="database", fill="#f8d7da", border_color="#dc3545", text_color="#000")
settings_cluster = Box("Configuration & Setup", fill="#f8f9fa", border_color="#6c757d", text_color="#000")

# Define Edges with Labels
edge1 = Edge(client_node, kafka_node, label="Push Data (wonko.producer)", style="dashed", arrowhead="none", direction="NORTH")
edge2 = Edge(kafka_node, wonko_node, label="Subscribe Streams (wonko-events)", style="dashed", arrowhead="none", direction="SOUTH")
edge3 = Edge(wonko_node, prometheus_node, label="Dynamic Metrics Export (/metrics)", style="solid", arrowhead="none", direction="NORTH")
edge4 = Edge(wonko_node, grafana_node, label="Fetch Time-Series Data", style="solid", arrowhead="none", direction="NORTH")
edge5 = Edge(wonko_node, pagerduty_node, label="Trigger Alerts (Incident Mgmt)", style="solid", arrowhead="none", direction="NORTH")
edge6 = Edge(settings_cluster, wonko_node, label="Kafka Zookeeper, PagerDuty Config", style="dotted", arrowhead="none", direction="SOUTH")

# Define Diagram
diagram = Box("Wonko Monitoring and Alerting Service Architecture", width="12", height="10")
diagram.add_node(client_node)
diagram.add_node(kafka_node)
diagram.add_node(wonko_node)
diagram.add_node(prometheus_node)
diagram.add_node(grafana_node)
diagram.add_node(pagerduty_node)
diagram.add_node(settings_cluster)
diagram.add_edge(edge1)
diagram.add_edge(edge2)
diagram.add_edge(edge3)
diagram.add_edge(edge4)
diagram.add_edge(edge5)
diagram.add_edge(edge6)

# Render
diagram.render("wonko_arch_view.svg")