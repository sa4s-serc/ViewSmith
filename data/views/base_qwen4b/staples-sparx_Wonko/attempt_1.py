from diagrams import cluster, Cloud
from diagrams.aws.general import Client, Server, Internet, Generic
from diagrams.onprem.queue import Kafka
from diagrams.saas.alerting import PagerDuty
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.k8s.controlplane import API

wonko_cluster = cluster("Wonko Monitoring and Alerting Service Architecture",
    [
        Client("Client Applications", style="shaded", fill="#e6f7ff", border_color="#007bff"),
        Kafka("Apache Kafka", shape="database", style="shaded", fill="#fff3cd", border_color="#ffc107"),
        API("Wonko Service (Ring/Compojure)", shape="server", style="shaded", fill="#d4edda", border_color="#28a745"),
        Prometheus("Prometheus", shape="database", style="shaded", fill="#d1ecf1", border_color="#17a2b8"),
        Grafana("Grafana", shape="database", style="shaded", fill="#fff3cd", border_color="#ffc107"),
        PagerDuty("PagerDuty", shape="database", style="shaded", fill="#f8d7da", border_color="#dc3545"),
    ]
)

# Establish Data Flow: Client pushes to Kafka
wonko_cluster.add_edge(Client, Kafka, label="Push Data (wonko.producer)")

# Establish Data Flow: Kafka to Wonko Service
wonko_cluster.add_edge(Kafka, API, label="Consume Streams (wonko-events)")

# Establish Data Flow: Internal Processing within Wonko
wonko_cluster.add_edge(API, Prometheus, label="Dynamic Metrics Export (/metrics)")
wonko_cluster.add_edge(API, Grafana, label="Fetch Time-Series Data")
wonko_cluster.add_edge(API, PagerDuty, label="Trigger Alerts (Incident Mgmt)")

wonko_cluster.render("wonko_arch_view.svg")