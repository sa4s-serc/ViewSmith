from diagrams import Diagram, Cluster
from diagrams.programming.language import C, Go
from diagrams.saas.cloud import GoogleCloud
from diagrams.onprem.database import Spanner
from diagrams.onprem.queue import PubSub
from diagrams.saas.chat import Dialogflow
from diagrams.generic import Box, App, Software, Database, Service

with Diagram("ShiftLeftSecurity_traceleft: Kernel-User Observability", show=False, direction="LR"):
    
    # Kernel Space Cluster
    with Cluster("Kernel Space (eBPF)", shape="box", fillcolor="#e8f5e9", style="rounded", penwidth=2):
        # Core Engine
        bpf_engine = Software("BPF Engine", "C/eBPF")
        bpf_engine = bpf_engine << App("Syscall Tracing (open/read/write)", style="rounded")
        bpf_engine = bpf_engine << App("Network Visibility (TCP/IPv6)", style="rounded")
        
        # Optimization Layer
        opt_layer = Service("Optimization", "SIMD/AVX2")
        opt_layer << App("Jump Tables", style="rounded")
        opt_layer << App("Protocol Buffers Serialization", style="rounded")
        
        # Memory Maps
        kernel_maps = Database("Shared Memory Maps", "Maps/LRU Caches")
        
        # Code Generation Source
        gen_pipeline = Service("Code Generation", "Schema-First")
        gen_pipeline << App("metagenerator", style="rounded")
        gen_pipeline << App("handler.c.tpl", style="rounded")
        gen_pipeline.connector_to(bpf_engine, label="Generates ABI Code", style="dashed", arrowhead="open")

    # User Space Cluster
    with Cluster("User Space (Go)", shape="box", fillcolor="#e3f2fd", style="rounded", penwidth=2):
        # Tracer/Collector
        tracer = Service("Tracer", "Go Runtime")
        tracer << App("Async Event Consumer", style="rounded")
        tracer << App("Deserialization", style="rounded")
        
        # Aggregation & Logic
        aggregator = Service("Aggregator", "Go Logic")
        aggregator << App("Event Correlation", style="rounded")
        aggregator << App("Metrics & Stats", style="rounded")
        aggregator << App("Security Analysis", style="rounded")
        
        # Internationalization & Crypto Utils
        intl_utils = Service("Intl Utils", "golang.org/x/text")
        intl_utils << App("Unicode Normalization", style="rounded")
        intl_utils << App("East Asian Width", style="rounded")
        
        crypto_utils = Service("Crypto", "ChaCha20/SHA-3")
        crypto_utils << App("Data Integrity (MACs)", style="rounded")
        
        # GCP Ecosystem
        gcp_ecosystem = Cluster("GCP Ecosystem", shape="box", fillcolor="#fff3e0", style="rounded")
        
        with Cluster("Storage & Messaging", shape="box", fillcolor="#f3e5f5", style="rounded"):
            pubsub = GoogleCloud("Pub/Sub", "Messaging")
            spanner = Spanner("Cloud Spanner", "Strongly Consistent DB")
            
        with Cluster("Alerting & Interface", shape="box", fillcolor="#ffebee", style="rounded"):
            container_analysis = Service("Container Analysis", "Findings")
            monitoring = Service("Cloud Monitoring", "Alerts")
            dialogflow = Dialogflow("Dialogflow", "NLP Interface")

    # Connections
    # Kernel to User
    kernel_maps.connector_to(tracer, label="Raw Events\n(Protobuf)", style="solid", arrowhead="orthogonal", penwidth=2)
    
    # Internal User Flow
    tracer.connector_to(aggregator, label="Process Events", style="solid")
    intl_utils.connector_to(aggregator, label="Normalize Text", style="dashed", arrowhead="open")
    crypto_utils.connector_to(tracer, label="Secure Transmission", style="dashed", arrowhead="open")
    
    # Aggregator to GCP
    aggregator.connector_to(pubsub, label="Stream Events", style="solid", arrowhead="orthogonal")
    aggregator.connector_to(spanner, label="Write Metadata", style="solid", arrowhead="orthogonal")
    aggregator.connector_to(container_analysis, label="Security Findings", style="solid", arrowhead="orthogonal")
    aggregator.connector_to(monitoring, label="Threshold Breach", style="solid", arrowhead="orthogonal")
    
    # Feedback Loops
    pubsub.connector_to(aggregator, label="Pull/Poll", style="dashed", arrowhead="open")
    dialogflow.connector_to(aggregator, label="Query Logs/NL", style="dashed", arrowhead="open")
    crypto_utils.connector_to(container_analysis, label="Sign Findings", style="dashed", arrowhead="open")
    
    # Code Gen
    gen_pipeline.connector_to(opt_layer, label="Defines Schema", style="dashed", arrowhead="open")

    # Styling
    bpf_engine.add_note("Subject: Emits Events")
    tracer.add_note("Observer: Consumes Events")
    gen_pipeline.add_note("Template Method Pattern")