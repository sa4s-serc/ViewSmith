from diagrams import Diagram, Edge
from diagrams.onprem.compute import Server
from diagrams.onprem.container import Docker
from diagrams.onprem.messaging import Kafka
from diagrams.onprem.network import Internet
from diagrams.onprem.monitoring import Grafana, Prometheus
from diagrams.onprem.security import Boundary
from diagrams.saas.alerting import Pagerduty
from diagrams.generic.blank import Blank


with Diagram("Wonko Monitoring & Alerting Service", filename="wonko_architecture"):
    # Services producing metrics and alerts (clients)
    service1 = Blank("Service: krikkit")
    service2 = Blank("Service: EP")
    service3 = Blank("Service: Eccentrica")

    # Wonko core service (self-hosted server)
    wonko = Server("Wonko\n(Clojure)\nMonitoring & Alerting Service")

    # Central Kafka cluster
    kafka = Kafka("Kafka\n(wonko-events, wonko-alerts)")

    # Centralized infrastructure components
    prometheus = Prometheus("Prometheus")
    pagerduty = Pagerduty("PagerDuty")

    # External visualization
    grafana = Grafana("Grafana\n(Alerting)")

    # Internet for external service producers
    internet = Internet("Internet\n(External Services)")

    # Wonko core service details
    wonko.config = "config.edn (EDN)"
    wonko.subsystems = "logging, alert threads, Kafka consumption, web server"

    # --- Producer/Consumer data flow ---
    # Services produce monitoring events via Kafka (wonko-client)
    service1 >> Edge(label="kafka producer\n(wonko-client)", color="lightblue") >> kafka
    service2 >> Edge(label="kafka producer\n(wonko-client)", color="lightblue") >> kafka
    service3 >> Edge(label="kafka producer\n(wonko-client)", color="lightblue") >> kafka
    internet >> Edge(label="wonko-client", color="lightblue") >> service1
    internet >> Edge(label="wonko-client", color="lightblue") >> service2
    internet >> Edge(label="wonko-client", color="lightblue") >> service3

    # Kafka cluster consumes messages
    kafka >> Edge(label="kafka consumer", color="lightblue") >> wonko

    # Wonko routes processed events
    wonko >> Edge(label=":alert-name fields", color="lightred") >> pagerduty
    wonko >> Edge(label="metrics export\n/:service/metrics", color="lightgreen") >> prometheus

    # Prometheus scrapes metrics
    prometheus >> Edge(label="HTTP scrape", color="lightgreen") >> grafana

    # --- Wonko Core Subsystems (contained components) ---
    wonko_subsystems = Boundary("Wonko Core Subsystems\n(src/wonko/core.clj)", color="gray")
    admin = Blank("Topic management\n(ZooKeeper)\nsrc/wonko/kafka/admin.clj")
    consumer = Blank("Kafka consumer\n(JSON parsing, dispatch)\nsrc/wonko/kafka/consume.clj")
    producer = Blank("Producer abstraction\n(src/wonko/kafka/produce.clj)")
    alert_handler = Blank("PagerDuty integration\n(retry/error handling)\nsrc/wonko/alert.clj")
    prom_export = Blank("Prometheus export\n(src/wonko/export/prometheus.clj)")
    registry = Blank("Metric registry\n(register.clj)")
    create_metrics = Blank("Metric factory\n(create.clj)")
    config_mgmt = Blank("Config management\n(EDN, config.edn)\nsrc/wonko/config.clj")
    web_server = Blank("Web server\n(metrics, clear-data)\nsrc/wonko/web_server.clj")
    utils = Blank("Utilities\n(thread pools)\nsrc/wonko/utils.clj")

    # Internal subsystem relationships
    admin >> Edge(label="topic create/delete/list", style="dashed", color="gray") >> kafka
    consumer >> Edge(label="consume events", style="dashed", color="gray") >> kafka
    producer >> Edge(label="send events", style="dashed", color="gray") >> kafka
    wonko_subsystems >> Edge(label="alert events", style="dotted", color="gray") >> alert_handler
    alert_handler >> Edge(label=":alert-name", style="dotted", color="gray") >> pagerduty
    wonko_subsystems >> Edge(label="metrics", style="dotted", color="gray") >> prom_export
    prom_export >> Edge(label="register", style="dotted", color="gray") >> registry
    registry >> Edge(label="create metric", style="dotted", color="gray") >> create_metrics
    create_metrics >> Edge(label="apply labels", style="dotted", color="gray") >> registry
    config_mgmt >> Edge(label="configure", style="dotted", color="gray") >> wonko_subsystems

    # Main Wonko entrypoint ties subsystems together
    wonko >> Edge(label="start subsystems", style="dashed", color="gray") >> wonko_subsystems
    wonko >> Edge(label="web endpoint", style="dashed", color="gray") >> web_server
    wonko_subsystems >> Edge(label="utils", style="dotted", color="gray") >> utils