from diagrams import Diagram, Cluster
from diagrams.programming.language import Python
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.web import Jetty, Http
from diagrams.onprem.messagebus import HttpBus
from diagrams.programming.flowchart import Process, Decision, Terminal
from diagrams.saas.alerting import Pagerduty

with Diagram(
    "Wonko: Centralized Monitoring and Alerting Service",
    show=False,
    direction="TB",
    config={
        "show_attr": True,
        "ratio": "compress",
        "fontname": "Helvetica"
    }
):
    # External Components
    external_services = Cluster("External Microservices (Staples SparX)", direction="LR", fillcolor="#f0f0f0", strokecolor="#333333")
    with external_services:
        service_1 = Python("Service A (e.g., krikkit)", shape="cylinder")
        service_2 = Python("Service B", shape="cylinder")
        service_3 = Python("Service C", shape="cylinder")
        service_1.strokecolor = "#ff6f00"
        service_2.strokecolor = "#ff6f00"
        service_3.strokecolor = "#ff6f00"
        service_1.fillcolor = "#fff8e1"
        service_2.fillcolor = "#fff8e1"
        service_3.fillcolor = "#fff8e1"
        
    # Data Flow: Push to Kafka
    kafka_cluster = Cluster("Apache Kafka Ingestion", fillcolor="#e3f2fd", strokecolor="#1565c0")
    with kafka_cluster:
        topics = Cluster("Kafka Topics", shape="folder")
        with topics:
            topic_events = Kafka("wonko-events")
            topic_alerts = Kafka("wonko-alerts")

    # Wonko Core Architecture
    wonko_core = Cluster("Wonko Core (JVM/Clojure)", fillcolor="#e1f5fe", strokecolor="#01579b")
    with wonko_core:
        # Thread Pools and Processing
        ingestion_thread_pool = Process("Ingestion Thread Pool", shape="process")
        consumers = Process("Kafka Consumers", shape="process")
        
        # Prometheus Integration
        prometheus_registry = Process("Dynamic Metric Registry", shape="process")
        prometheus_obj = Process("Prometheus Java Objects", shape="process")
        prometheus_endpoint = Http("/metrics", shape="database")
        
        # Alerting Pipeline
        alert_filter = Decision(":alert-name?", shape="diamond")
        pagerduty_thread_pool = Process("Alert Dispatch Thread Pool", shape="process")
        pagerduty_api = HttpBus("PagerDuty API", shape="notes")

    # Web Server Layer
    web_server = Cluster("Wonko Web Server (Jetty)", fillcolor="#fff3e0", strokecolor="#e65100")
    with web_server:
        jetty_server = Jetty("Jetty Server", shape="cylinder")
        management_api = Http("/:service/metrics", shape="display")
        prometheus_scrape = Http("Prometheus Scraper", shape="display")

    # External Monitors
    prometheus_external = Prometheus("Prometheus Server", shape="database")
    pagerduty_external = Pagerduty("PagerDuty", shape="service")

    # Connectors and Data Flow
    # Services push to Kafka
    service_1 >> topic_events
    service_2 >> topic_events
    service_3 >> topic_alerts
    
    # Kafka to Wonko Ingestion
    topic_events >> consumers
    topic_alerts >> consumers
    
    # Ingestion to Processing
    consumers >> ingestion_thread_pool
    ingestion_thread_pool >> consumers
    
    # Dynamic Metric Creation Logic
    consumers >> prometheus_registry
    prometheus_registry >> prometheus_obj
    prometheus_obj << Decision("sanitize_name()", shape="diamond")
    prometheus_obj >> prometheus_endpoint
    
    # Service Isolation & Web Exposure
    prometheus_endpoint <== management_api
    management_api >> jetty_server
    prometheus_scrape << prometheus_endpoint
    
    # Alerting Logic
    consumers >> alert_filter
    alert_filter << Decision("Is Alert?", shape="diamond")
    alert_filter >> pagerduty_thread_pool
    pagerduty_thread_pool >> pagerduty_api
    
    # External Consumption
    prometheus_endpoint >> prometheus_external
    pagerduty_api >> pagerduty_external
    
    # Lifecycle and Configuration
    config_file = Terminal("config.edn", shape="document")
    lifecycle = Process("Lifecycle Manager (bin/svc)", shape="process")
    
    config_file >> lifecycle
    lifecycle >> jetty_server
    lifecycle >> topic_events
    lifecycle >> prometheus_obj

    # Styling
    for node in [consumers, ingestion_thread_pool, pagerduty_thread_pool]:
        node.fillcolor = "#e8f5e9"
        node.strokecolor = "#2e7d32"
        
    for node in [prometheus_registry, prometheus_obj]:
        node.fillcolor = "#f3e5f5"
        node.strokecolor = "#7b1fa2"
        
    jetty_server.fillcolor = "#ffebee"
    jetty_server.strokecolor = "#c62828"