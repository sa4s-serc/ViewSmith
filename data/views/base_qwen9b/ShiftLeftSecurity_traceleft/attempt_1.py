from diagrams import Cluster, Diagram
from diagrams.onprem import language
from diagrams.onprem import container
from diagrams.onprem import network
from diagrams.onprem import database
from diagrams.saas import cdn
from diagrams.programming import framework
from diagrams.programming import runtime
from diagrams.programming import flowchart
from diagrams import Box, Graph
from diagrams import App, Service, Software, Cloud

# Define the diagram style and layout
with Diagram("ShiftLeftSecurity/traceleft: Kernel-User Space Observability", show=False, rankdir="LR"):
    
    # --- Kernel Space Cluster ---
    with Cluster("Kernel Space (eBPF)", shape="box", penwidth=2, fillcolor="#e8f5e9", style="rounded"):
        # Core eBPF Engine
        bpf_engine = Software("BPF Engine", "C/eBPF")
        bpf_engine = bpf_engine << App("Syscall Tracing", style="rounded")
        bpf_engine = bpf_engine << App("Network Visibility", style="rounded")
        
        # Specific Instrumentation Strategies
        with Cluster("Instrumentation Strategies", shape="box", penwidth=1, fillcolor="#fff9c4", style="rounded"):
            syscall_handler = Service("Syscall Handler", "C")
            syscall_handler = syscall_handler << App("open/read/write", style="rounded")
            syscall_handler = syscall_handler << App("chmod/mkdir", style="rounded")
            
            network_handler = Service("Network Handler", "C")
            network_handler = network_handler << App("TCP/IP Stack", style="rounded")
            network_handler = network_handler << App("Socket Lifecycle", style="rounded")
            
            # Optimization Logic
            opt_logic = Service("Optimization", "SIMD/AVX2")
            opt_logic << App("Jump Tables", style="rounded")
            opt_logic << App("Data Serialization", style="rounded")
            opt_logic = opt_logic << box("Protocol Buffers", "Raw Payloads")

        # Kernel Maps (Shared Memory)
        kernel_maps = Service("Kernel Maps", "Maps/LRU")
        kernel_maps << App("Event Buffers", style="rounded")
        kernel_maps << App("State Caches", style="rounded")

        # Code Generation Pipeline (Source of Truth)
        gen_pipeline = Service("Gen Pipeline", "C Templates")
        gen_pipeline << App("metagenerator", style="rounded")
        gen_pipeline << App("handler.c.tpl", style="rounded")
        gen_pipeline.connector_to(bpf_engine, label="Generates ABI Code")

    # --- User Space Cluster ---
    with Cluster("User Space (Go)", shape="box", penwidth=2, fillcolor="#e3f2fd", style="rounded"):
        # Tracer/Collector
        tracer = Service("Tracer", "Go")
        tracer = tracer << App("Event Consumer", style="rounded")
        tracer = tracer << App("Deserialization", style="rounded")
        
        # Data Aggregation & Intelligence
        aggregator = Service("Aggregator/Analyzer", "Go")
        aggregator << App("Event Correlation", style="rounded")
        aggregator << App("Metrics/Stats", style="rounded")
        aggregator << App("Security Analysis", style="rounded")
        
        # Ecosystem Integrations
        gcp_cluster = Cluster("GCP Ecosystem", shape="box", penwidth=1, fillcolor="#fff3e0", style="rounded")
        
        with Cluster("Storage & Messaging", shape="box", penwidth=1, fillcolor="#f3e5f5", style="rounded"):
            pubsub = Cloud("Pub/Sub", "Messaging")
            spanner = database("Cloud Spanner", "Metadata DB")
        
        with Cluster("Security & Alerting", shape="box", penwidth=1, fillcolor="#ffebee", style="rounded"):
            container_analysis = Service("Container Analysis", "Findings")
            monitoring = Service("Cloud Monitoring", "Alerts")
            dialogflow = Service("Dialogflow", "NLP Interface")

        # Internationalization & Crypto
        utils = Cluster("Utils (Go)", shape="box", penwidth=1, fillcolor="#f1f8e9", style="rounded")
        text_utils = Service("Intl Utils", "golang.org/x/text")
        text_utils << App("Unicode Lookup", style="rounded")
        text_utils << App("East Asian Width", style="rounded")
        
        crypto_utils = Service("Crypto", "ChaCha20/XSalsa20/SHA3")
        crypto_utils << App("Data Integrity", style="rounded")
        crypto_utils << App("MACs/Signatures", style="rounded")

    # --- Inter-Cluster Connections ---
    # Kernel to User
    kernel_maps.connector_to(tracer, label="eBPF Maps\n(Shared Memory)", style="bold", arrowhead="orthogonal")
    
    tracer.connector_to(aggregator, label="Raw Events", style="bold", arrowhead="orthogonal")
    
    # Internal User Space Flow
    aggregator.connector_to(pubsub, label="Stream Events", style="bold", arrowhead="orthogonal")
    aggregator.connector_to(spanner, label="Write Metadata", style="bold", arrowhead="orthogonal")
    aggregator.connector_to(container_analysis, label="Security Findings", style="bold", arrowhead="orthogonal")
    aggregator.connector_to(monitoring, label="Threshold Breach", style="bold", arrowhead="orthogonal")
    
    # GCP to User (Feedback Loop)
    pubsub.connector_to(aggregator, label="Pull Events", style="dashed", arrowhead="open")
    dialogflow.connector_to(aggregator, label="Query Logs/NL", style="dashed", arrowhead="open")
    
    # Code Gen to Kernel
    gen_pipeline.connector_to(syscall_handler, label="Inject Logic", style="dashed", arrowhead="open")
    gen_pipeline.connector_to(network_handler, label="Inject Logic", style="dashed", arrowhead="open")
    
    # Optimization Flow
    opt_logic.connector_to(bpf_engine, label="Dispatch", style="bold", arrowhead="orthogonal")
    
    # Utils Support
    text_utils.connector_to(aggregator, label="Normalize Text", style="dashed", arrowhead="open")
    crypto_utils.connector_to(tracer, label="Secure Transmission", style="dashed", arrowhead="open")
    crypto_utils.connector_to(container_analysis, label="Sign Findings", style="dashed", arrowhead="open")

    # Styling specific nodes for clarity
    tracer = tracer << App("Go Runtime Bridge", "Adapter Pattern")
    bpf_engine = bpf_engine << App("SIMD Accelerated", "Performance")
    
    # Annotations for architectural patterns
    bpf_engine.add_note("Subject: Emits Events")
    tracer.add_note("Observer: Consumes Events")
    gen_pipeline.add_note("Specification-Driven Code Gen")
    
    # Legend area
    legend = Graph(
        "Legend",
        "Kernel Space: Green",
        "User Space: Blue",
        "GCP: Orange",
        "Utils: Light Green",
        "Dashed: Async/Feedback",
        "Solid: Sync/Data Flow",
    )
    # Note: Graph is for text, we rely on node styling and subgraphs for the visual legend