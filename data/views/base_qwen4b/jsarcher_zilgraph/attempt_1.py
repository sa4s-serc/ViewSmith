from diagrams import Cluster, Graph
from diagrams.generic import Client, Server, Database, Service as GenericService
from diagrams.programming import Python
from diagrams.programming.flowchart import Process
from diagrams.aws.network import CloudFront
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import MongoDB, Elasticsearch
from diagrams.programming.framework import Flask
from diagrams.onprem.monitoring import Grafana, Kibana

# Define styles for node differentiation
style_source = "fill:#f0f0f0,stroke:#333,stroke-width:2px"
style_processing = "fill:#e3f2fd,stroke:#1976d2,stroke-width:2px"
style_storage = "fill:#fff3e0,stroke:#ef6c00,stroke-width:2px"
style_vis = "fill:#e8f5e9,stroke:#388e3c,stroke-width:2px"
style_infra = "fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px"

graph = Graph("Zilgraph Architecture View", node_shape="box", direction="TB")

# 1. Source Layer
graph.add("Zilliqa MainNet", Client, style=style_source)
graph.add("Zilliqa Seed Node API", Client, style=style_source, label="Seed Node API")

# 2. Processing Layer
cluster_processing = Cluster("Processing Layer (Python Modules)", node_shape="box", style="fill:#fff9c4,stroke:#fbc02d,stroke-width:2px")
graph.add(cluster_processing)

# Crawlers
graph.add("zilcrawl.py", Python, style=style_processing)
graph.add("zilswap.py", Python, style=style_processing)
graph.add("zillog.py", Python, style=style_processing)

# 3. Storage Layer
cluster_storage = Cluster("Storage Layer (Dual-DB)", node_shape="box", style="fill:#e0f7fa,stroke:#006064,stroke-width:2px")
graph.add(cluster_storage)

# MongoDB (Raw Data)
graph.add("MongoDB", MongoDB, style=style_storage)

# Elasticsearch (Aggregated Data/Logs)
graph.add("Elasticsearch", Elasticsearch, style=style_storage)

# 4. Caching
graph.add("zilgraph.json (Local Cache)", GenericService, style=style_storage, label="JSON Cache")

# 5. Visualization Layer
cluster_vis = Cluster("Visualization Layer (Bokeh/Flask)", node_shape="box", style="fill:#f1f8e9,stroke:#827717,stroke-width:2px")
graph.add(cluster_vis)

# Bokeh Server (Pie/Table views)
graph.add("bokeh_server (Pie)", Flask, style=style_vis, label="Bokeh Server")
graph.add("bokeh_server (Table)", Flask, style=style_vis, label="Bokeh Server")

# Kibana
graph.add("Kibana", Kibana, style=style_vis, label="Log Exploration")

# 6. Infrastructure
cluster_infra = Cluster("Infrastructure (Nginx Proxy)", node_shape="box", style="fill:#eceff1,stroke:#455a64,stroke-width:2px")
graph.add(cluster_infra)

graph.add("Nginx Reverse Proxy", Nginx, style=style_infra)
graph.add("SSL/TLS Handler", Server, style=style_infra, label="SSL Termination")

# Draw Connections with Styles

# Source to Processing
graph.edge("Zilliqa MainNet", "zilcrawl.py", label="Fetch Blocks/Events", dir="RR")
graph.edge("Zilliqa Seed Node API", "zilcrawl.py", label="API Call", dir="RR")

# Processing to Storage
graph.edge("zilcrawl.py", "MongoDB", label="Store Raw Events", dir="RR")
graph.edge("zilswap.py", "MongoDB", label="Store Swap Metrics", dir="RR")
graph.edge("zillog.py", "Elasticsearch", label="Update Logs/Index", dir="RR")
graph.edge("zilswap.py", "Elasticsearch", label="Store Aggregated Data", dir="RR")

# Cache Handling
graph.edge("zilcrawl.py", "zilgraph.json", label="Populate Cache", dir="RR")
graph.edge("bokeh_server (Pie)", "zilgraph.json", label="Query Cache", dir="RR")
graph.edge("bokeh_server (Table)", "zilgraph.json", label="Query Cache", dir="RR")

# Infrastructure to Visualization
# Nginx routes to services
graph.edge("Nginx Reverse Proxy", "bokeh_server (Pie)", label="Port 5006", dir="RR", style="dashed")
graph.edge("Nginx Reverse Proxy", "Kibana", label="Port 5601", dir="RR", style="dashed")
graph.edge("Nginx Reverse Proxy", "bokeh_server (Table)", label="Port 4202", dir="RR", style="dashed")
graph.edge("SSL/TLS Handler", "Nginx Reverse Proxy", label="HTTPS Redirect", dir="RR")

# Kibana Integration
graph.edge("Elasticsearch", "Kibana", label="Index Data", dir="RR")

# Styling for specific edges to denote flow
graph.edge("zillog.py", "zillog.py", label="Loop Monitor", dir="RR", style="dotted")