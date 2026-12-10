from diagrams import Cluster, Cloud, Edge, Graph
from diagrams.aws.network import ALB
from diagrams.aws.network import ELB
from diagrams.aws.general import Client
from diagrams.onprem.vcs import GitHub
from diagrams.onprem.network import Nginx
from diagrams.programming.language import Go, C
from diagrams.programming.framework import Dapr
from diagrams.elastic.observability import Observability
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.database import Cassandra
from diagrams.onprem.messaging import Kafka
from diagrams.gcp.network import CloudFront
from diagrams.gcp.network import Armor
from diagrams.gcp.network import CDN
from diagrams.gcp.analytics import BigQuery
from diagrams.gcp.ml import VisionAPI
from diagrams.gcp.ml import NaturalLanguageAPI
from diagrams.gcp.database import Spanner
from diagrams.gcp.data import PubSub
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import StartEnd

# Define the main diagram
graph = Graph("ShiftLeftSecurity_traceleft Architecture", direction="TB", style="rounded")

# Layer 1: Client & External Interfaces
graph += Client("Security Analyst", "Client")
graph += GitHub("External CI/CD", style="fill=1E1E1E")
graph += CloudFront("CDN", "CloudFront")
graph += Armor("WAF/Protection", style="fill=#FF9900")

# Layer 2: Ingestion & Orchestration
graph += Process("Tracer Orchestration", "Process", style="fill=8B4513")
graph += Process("Code Generator", "Process", style="fill=8B4513")
graph += Dapr("Service Mesh", style="fill=#0078D4")

# Layer 3: Kernel Layer (eBPF)
graph += Cluster("Kernel Layer (eBPF)", [
    C("bpf/trace_events.c", "C Code"),
    C("battery/handler.c.tpl", "Template Handler"),
    C("events-map.h", "Shared Memory Maps"),
    C("events-structs-generated.h", "Generated Structs")
])

# Layer 4: User Space (Go Engine)
graph += Cluster("User Space (Go Engine)", [
    Go("tracer/tracer.go", "Tracer"),
    Go("metrics/aggregator.go", "Aggregator"),
    Go("cli/main.go", "CLI"),
    Go("probe/probe.go", "Probe Manager")
])

# Layer 5: Cloud Backend (GCP)
graph += Cluster("Google Cloud Platform", [
    PubSub("Pub/Sub", style="fill=#34A853"),
    Spanner("Spanner", style="fill=#4285F4"),
    BigQuery("BigQuery", style="fill=#34A853"),
    VisionAPI("Vision API", style="fill=#34A853"),
    NaturalLanguageAPI("NLP API", style="fill=#34A853")
])

# Connections: Client to Orchestration
graph += Edge(Style="dashed", Arrow="none", **Client, **Process)
graph += Edge(Style="dashed", Arrow="none", **GitHub, **Process)

# Connections: Orchestration to Kernel
graph += Edge(Style="dashed", Arrow="none", **Process, **Cluster("Kernel Layer (eBPF)"))
graph += Edge(Style="dashed", Arrow="none", **Process, **Cluster("User Space (Go Engine)"))

# Connections: Kernel to User Space (Zero-copy)
graph += Edge(Style="dashed", Arrow="none", **Cluster("Kernel Layer (eBPF)"), **Go("tracer/tracer.go", "Tracer"))

# Connections: User Space to Cloud
graph += Edge(Style="dashed", Arrow="none", **Go("metrics/aggregator.go", "Aggregator"), **PubSub("Pub/Sub", style="fill=#34A853"))
graph += Edge(Style="dashed", Arrow="none", **PubSub("Pub/Sub", style="fill=#34A853"), **Spanner("Spanner", style="fill=#4285F4"))

# Connections: Cloud Services
graph += Edge(Style="dashed", Arrow="none", **Spanner("Spanner", style="fill=#4285F4"), **BigQuery("BigQuery", style="fill=#34A853"))
graph += Edge(Style="dashed", Arrow="none", **BigQuery("BigQuery", style="fill=#34A853"), **VisionAPI("Vision API", style="fill=#34A853"))

# Connections: Generation Pipeline
graph += Edge(Style="dashed", Arrow="none", **Process("Tracer Orchestration", "Process", style="fill=8B4513"), **C("events-structs-generated.h", "Generated Structs"))
graph += Edge(Style="dashed", Arrow="none", **C("events-structs-generated.h", "Generated Structs"), **Go("tracer/tracer.go", "Tracer"))

# Add Legend/Annotations for architectural highlights
# Security & Observability
graph += Cluster("Shift-Left Security & Observability", [
    Process("Tracer Orchestration", "Process", style="fill=8B4513"),
    Cluster("Kernel Layer (eBPF)", [
        C("bpf/trace_events.c", "C Code"),
        C("battery/handler.c.tpl", "Template Handler"),
        C("events-map.h", "Shared Memory Maps"),
        C("events-structs-generated.h", "Generated Structs")
    ])
])

# Finalize and print the diagram
print(graph)