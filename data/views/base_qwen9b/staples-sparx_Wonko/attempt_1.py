from diagrams import Diagram, Cluster
from diagrams.programming.language import Python
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.web import Jetty, Http
from diagrams.onprem.messagebus import HttpBus
from diagrams.onprem.security import Firewall
from diagrams.programming.flowchart import Process, Decision, Terminal
from diagrams.onprem.cdn import Cloudfront
import graphviz

with Diagram(
    "Wonko: Centralized Monitoring and Alerting Service",
    show=False,
    direction="TB",
    config={
        "show_attr": True,
        "ratio": "compress"
    }
):
    # External Components
    external_services = Cluster("External Microservices (Staples SparX)", direction="LR")
    with external_services:
        service_1 = Python("Service A (e.g., krikkit)")
        service_2 = Python("Service B")
        service_3 = Python("Service C")
        
    # Data Flow: Push to Kafka
    kafka_cluster = Cluster("Apache Kafka Ingestion", direction="LR", fillcolor="#f9f9f9", strokecolor="#666666")
    with kafka_cluster:
        topics = Kafka("Kafka Topics")
        topics += [
            Kafka("wonko-events"),
            Kafka("wonko-alerts")
        ]
    
    # Wonko Core Architecture
    wonko_core = Cluster("Wonko Core (JVM/Clojure)", fillcolor="#e1f5fe", strokecolor="#01579b")
    with wonko_core:
        # Thread Pools and Processing
        ingestion_thread_pool = Process("Ingestion Thread Pool")
        consumers = Process("Kafka Consumers")
        
        # Prometheus Integration
        prometheus_registry = Process("Dynamic Metric Registry")
        prometheus_obj = Process("Prometheus Java Objects")
        prometheus_endpoint = Http("/metrics")
        
        # Alerting Pipeline
        alert_filter = Decision(":alert-name?", shape="diamond")
        pagerduty_thread_pool = Process("Alert Dispatch Thread Pool")
        pagerduty_api = HttpBus("PagerDuty API")

    # Web Server Layer
    web_server = Cluster("Wonko Web Server (Jetty)", fillcolor="#fff3e0", strokecolor="#e65100")
    with web_server:
        jetty_server = Jetty("Jetty Server")
        management_api = Http("/:service/metrics")
        prometheus_scrape = Http("Prometheus Scraper")

    # External Monitors
    prometheus_external = Prometheus("Prometheus Server")
    pagerduty_external = HttpBus("PagerDuty")

    # Connectors and Data Flow
    # Services push to Kafka
    service_1 >> Kafka("wonko-events")
    service_2 >> Kafka("wonko-events")
    service_3 >> Kafka("wonko-alerts")
    
    # Kafka to Wonko Ingestion
    Kafka("wonko-events") >> consumers
    Kafka("wonko-alerts") >> consumers
    
    # Ingestion to Processing
    consumers >> ingestion_thread_pool
    ingestion_thread_pool >> consumers
    
    # Dynamic Metric Creation Logic
    consumers >> prometheus_registry
    prometheus_registry >> prometheus_obj
    prometheus_obj << Decision("sanitize_name()", shape="diamond")
    prometheus_obj >> prometheus_endpoint
    
    # Service Isolation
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
    config_file = Terminal("config.edn")
    lifecycle = Process("Lifecycle Manager (bin/svc)")
    
    config_file >> lifecycle
    lifecycle >> jetty_server
    lifecycle >> Kafka("wonko-events")
    lifecycle >> prometheus_object
    
    # Styling
    for node in [service_1, service_2, service_3]:
        node.shape = "cylinder"
        node.fillcolor = "#fff8e1"
        node.strokecolor = "#ff6f00"
        
    for node in [consumers, ingestion_thread_pool, pagerduty_thread_pool]:
        node.shape = "process"
        node.fillcolor = "#e8f5e9"
        node.strokecolor = "#2e7d32"
        
    for node in [prometheus_registry, prometheus_obj]:
        node.shape = "process"
        node.fillcolor = "#f3e5f5"
        node.strokecolor="#7b1fa2"
        
    jetty_server.shape = "cylinder"
    jetty_server.fillcolor = "#ffebee"
    jetty_server.strokecolor = "#c62828"