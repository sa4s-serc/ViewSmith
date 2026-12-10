from diagrams import Cloud, Edge, Graph
from diagrams.aws.security import GuardDuty
from diagrams.aws.security import SecurityHub
from diagrams.gcp.network import PubSub
from diagrams.gcp.database import Spanner
from diagrams.gcp.ml import VisionAPI
from diagrams.gcp.ml import NaturalLanguageAPI
from diagrams.onprem.inmemory import Redis
from diagrams.programming.language import Go
from diagrams.programming.language import C
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import InputOutput
from diagrams.onprem.container import Docker
from diagrams.onprem.monitoring import Grafana

# Define the main diagram
graph = Graph("ShiftLeftSecurity_traceleft Architecture", direction="TB", style="rounded")

# 1. User & Client Layer
graph += StartEnd("Security Analyst", "User")
graph += Edge(Style="dashed", Arrow="normal", label="CLI/API")
graph += Process("ShiftLeftSecurity CLI", "Process", style="fill=#0078D4")

# 2. Ingestion & Orchestration Layer
graph += Edge(Style="dashed", Arrow="normal", label="gRPC/Shared Memory")
graph += Process("Tracer Engine", "Process", style="fill=#555", label="Go Engine")
graph += Process("Code Generator", "Process", style="fill=#000", label="Protobuf Gen")
graph += Edge(Style="dashed", Arrow="normal", label="Generated Code")
graph += Process("Template Handler", "Process", style="fill=#000", label="C Template")

# 3. Kernel Layer (eBPF) - Represented as a container for the C code
graph += Cluster("Kernel Layer (eBPF)", [
    C("bpf/trace_events.c", "Syscall Hooks"),
    C("battery/handler.c.tpl", "Handler Templates"),
    C("events-structs-generated.h", "Shared Memory Maps")
], style="fill=#FFF59D", label="Zero-Copy eBPF", left="0", top="0")

# 4. User Space Orchestration (Go)
graph += Cluster("User Space (Go)", [
    C("cli/main.go", "CLI Controller"),
    Go("tracer/tracer.go", "Tracer Loop"),
    Go("metrics/aggregator.go", "Metrics Aggregation"),
    Go("probe/probe.go", "Probe Manager"),
    C("config.proto", "Schema Definition"),
], style="fill=#E1F5FE", label="Aggregation & Processing")

# 5. Cloud Backend (GCP)
graph += Cluster("Google Cloud Platform", [
    PubSub("Cloud Pub/Sub", style="fill=#34A853"),
    Spanner("Cloud Spanner", style="fill=#4285F4"),
    GuardDuty("GuardDuty API", style="fill=#34A853"),
    SecurityHub("Security Hub", style="fill=#34A853"),
    VisionAPI("Cloud Vision API", style="fill=#34A853"),
    NaturalLanguageAPI("Cloud NLP API", style="fill=#34A853"),
], style="fill=#F5F5F5", label="Cloud Intelligence & Storage")

# 6. Local Orchestration (Docker/K8s)
graph += Docker("Docker/K8s Container", style="fill=#6272a4")
graph += Edge(Style="dashed", Arrow="normal", label="Container Runtime")
graph += Docker("Docker/K8s Container", style="fill=#6272a4")

# Connections: User to Tracer
graph += Edge(Style="dashed", Arrow="normal", label="Command Injection")
graph += Edge(Style="dashed", Arrow="normal", label="PID Injection")
graph += Edge(Style="dashed", Arrow="normal", label="Shared Memory (Ring Buffer)")

# Connections: Tracer to Kernel
graph += Edge(Style="dashed", Arrow="normal", label="eBPF Maps")
graph += Edge(Style="dashed", Arrow="normal", label="Kernel Hooks")
graph += Edge(Style="dashed", Arrow="normal", label="Syscall Trace")

# Connections: Kernel to User Space
graph += Edge(Style="dashed", Arrow="normal", label="Zero-Copy Transfer", color="#000000")

# Connections: User Space to Cloud
graph += Edge(Style="dashed", Arrow="normal", label="Pub/Sub Stream")
graph += Edge(Style="dashed", Arrow="normal", label="DLP Scan")
graph += Edge(Style="dashed", Arrow="normal", label="Vulnerability Check")
graph += Edge(Style="dashed", Arrow="normal", label="NLP Analysis")

# Connections: Internal Logic
graph += Edge(Style="dashed", Arrow="normal", label="Code Synthesis")
graph += Edge(Style="dashed", Arrow="normal", label="Template Fill")

# Connections: Container Environment
graph += Edge(Style="dashed", Arrow="normal", label="Runtime")
graph += Edge(Style="dashed", Arrow="normal", label="Isolation")

print(graph)