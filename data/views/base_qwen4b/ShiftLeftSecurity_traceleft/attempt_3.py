from diagrams import Cloud, Edge, Graph, GraphContainer
from diagrams.aws.security import GuardDuty, SecurityHub
from diagrams.gcp.network import PubSub
from diagrams.gcp.database import Spanner
from diagrams.gcp.ml import VisionAPI, NaturalLanguageAPI
from diagrams.onprem.monitoring import Grafana
from diagrams.programming.language import Go
from diagrams.programming.language import C
from diagrams.onprem.container import Docker

# Define the main diagram
graph = GraphContainer(
    Graph("ShiftLeftSecurity_traceleft Architecture", direction="TB", style="rounded", label="Kernel-User-Cloud Hybrid"),
    style="rounded",
)

# 1. User & Kernel Interaction
graph += GraphContainer(
    Graph("User Space & Kernel Interaction", direction="LR", style="filled"),
    style="filled",
    label="Shift-Left Security Engine"
)

# Kernel Layer (Left) - eBPF
kernel_cluster = GraphContainer(
    Graph("Kernel Layer (eBPF)", direction="LR", style="filled"),
    style="filled",
    label="Kernel (Zero-Copy)"
)
kernel_cluster += C("bpf/trace_events.c", "Syscall Hooks", style="fill=#C0C0C0")
kernel_cluster += C("battery/handler.c.tpl", "Handler Templates", style="fill=#C0C0C0")
kernel_cluster += C("events-structs-generated.h", "Shared Memory Maps", style="fill=#C0C0C0")

# User Space (Right) - Go
user_cluster = GraphContainer(
    Graph("User Space (Go)", direction="LR", style="filled"),
    style="filled",
    label="User Space (Aggregator)"
)
user_cluster += Go("cli/main.go", "CLI Controller", style="fill=#0078D4")
user_cluster += Go("tracer/tracer.go", "Tracer Loop", style="fill=#0078D4")
user_cluster += Go("metrics/aggregator.go", "Metrics Aggregation", style="fill=#0078D4")
user_cluster += Go("probe/probe.go", "Probe Manager", style="fill=#0078D4")
user_cluster += C("config.proto", "Schema Definition", style="fill=#FF9800")

# 2. Cloud Backend (Bottom) - GCP
cloud_layer = GraphContainer(
    Graph("Google Cloud Platform", direction="LR", style="filled"),
    style="filled",
    label="Cloud Intelligence & Storage"
)
cloud_layer += PubSub("Cloud Pub/Sub", style="fill=#34A853")
cloud_layer += Spanner("Cloud Spanner", style="fill=#4285F4")
cloud_layer += GuardDuty("GuardDuty API", style="fill=#FF5722")
cloud_layer += SecurityHub("Security Hub", style="fill=#FF5722")
cloud_layer += VisionAPI("Cloud Vision API", style="fill=#FF5722")
cloud_layer += NaturalLanguageAPI("Cloud NLP API", style="fill=#FF5722")

# 3. Connections
# Kernel to User Space (Zero-Copy)
graph += Edge(kernel_cluster, user_cluster, style="dashed", label="Zero-Copy Maps", arrow="normal")

# User Space to Cloud (Streaming & Analysis)
graph += Edge(user_cluster, cloud_layer, style="dashed", label="Pub/Sub Stream")
graph += Edge(user_cluster, cloud_layer, style="dashed", label="DLP Scan", arrow="normal")
graph += Edge(user_cluster, cloud_layer, style="dashed", label="Vulnerability Check", arrow="normal")
graph += Edge(user_cluster, cloud_layer, style="dashed", label="NLP Analysis", arrow="normal")

# User Space to Monitoring (Alerting)
graph += Edge(user_cluster, Grafana, style="dashed", label="Metrics Export", arrow="normal")

# Container Orchestration (Local Context)
graph += GraphContainer(
    Graph("Container Runtime", direction="LR", style="filled"),
    style="filled",
    label="Docker/K8s Runtime"
)
graph += Docker("ShiftLeftSecurity Container", style="fill=#6272a4")
graph += Edge(user_cluster, Docker, style="dashed", label="Process Injection", arrow="normal")

# Print the graph
print(graph)