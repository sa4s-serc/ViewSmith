from diagrams import *
from diagrams.onprem.network import Nginx
from diagrams.programming import Python
from diagrams.programming.framework import Flask
from diagrams.onprem.monitoring import Kibana
from diagrams.onprem.database import MongoDB
from diagrams.onprem.database import Elasticsearch
from diagrams.aws.general import Client as ExternalClient
from diagrams.generic import Server

# Define styles
style_source = "fill:#e3f2fd,stroke:#1565c0,stroke-width:2px"
style_processing = "fill:#fff8e1,stroke:#f57f17,stroke-width:2px"
style_storage = "fill:#f1f8e9,stroke:#33691e,stroke-width:2px"
style_vis = "fill:#f3e5f5,stroke:#7b1fa2,stroke-width:2px"
style_infra = "fill:#eceff1,stroke:#455a64,stroke-width:2px"
style_cache = "fill:#fff3e0,stroke:#ef6c00,stroke-width:2px,fill-style=dashed"

# Create Graph
graph = Graph("Zilgraph Architecture View", node_shape="box", direction="TB", rankdir="LR")

# 1. Source Layer
graph.add("Zilliqa MainNet", ExternalClient, style=style_source, label="Zilliqa MainNet", shape="db")
graph.add("Zilliqa Seed Node API", ExternalClient, style=style_source, label="Seed Node API", shape="db")

# 2. Processing Layer
cluster_processing = Cluster("Processing Layer (Python Modules)", node_shape="box", style="fill:#fff9c4,stroke:#fbc02d,stroke-width:2px")
graph.add(cluster_processing)

graph.add("zilcrawl.py", Python, style=style_processing, label="Crawler (Data Fetch)", shape="box")
graph.add("zilswap.py", Python, style=style_processing, label="Swap Logic (Aggregation)", shape="box")
graph.add("zillog.py", Python, style=style_processing, label="Log Monitor (Real-time)", shape="box")

# 3. Storage Layer
cluster_storage = Cluster("Storage Layer (Dual-DB)", node_shape="box", style="fill:#e0f7fa,stroke:#006064,stroke-width:2px")
graph.add(cluster_storage)

graph.add("MongoDB", MongoDB, style=style_storage, label="Raw Events & State", shape="db")
graph.add("Elasticsearch", Elasticsearch, style=style_storage, label="Aggregated Data & Logs", shape="db")

# 4. Caching Layer
graph.add("zilgraph.json", Server, style=style_cache, label="Local JSON Cache", shape="box")

# 5. Visualization & Monitoring Layers
cluster_vis = Cluster("Visualization & UI Layer", node_shape="box", style="fill:#f1f8e9,stroke:#827717,stroke-width:2px")
graph.add(cluster_vis)

graph.add("Bokeh Dashboard (Pie)", Flask, style=style_vis, label="Interactive Charts (SSR)", shape="app")
graph.add("Bokeh Dashboard (Table)", Flask, style=style_vis, label="Data Tables", shape="app")
graph.add("Kibana", Kibana, style=style_vis, label="Log Exploration", shape="app")

# 6. Infrastructure Layer
cluster_infra = Cluster("Infrastructure (Nginx Proxy)", node_shape="box", style="fill:#eceff1,stroke:#455a64,stroke-width:2px")
graph.add(cluster_infra)

graph.add("Nginx Reverse Proxy", Nginx, style=style_infra, label="SSL Termination & Routing", shape="box")

# Draw Connections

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
graph.edge("Bokeh Dashboard (Pie)", "zilgraph.json", label="Query Cache", dir="RR")
graph.edge("Bokeh Dashboard (Table)", "zilgraph.json", label="Query Cache", dir="RR")

# Infrastructure to Visualization
# Nginx routes to services
graph.edge("Nginx Reverse Proxy", "Bokeh Dashboard (Pie)", label="Port 5006", dir="RR", style="dashed")
graph.edge("Nginx Reverse Proxy", "Bokeh Dashboard (Table)", label="Port 4202", dir="RR", style="dashed")
graph.edge("Nginx Reverse Proxy", "Kibana", label="Port 5601", dir="RR", style="dashed")

# Elasticsearch to Kibana
graph.edge("Elasticsearch", "Kibana", label="Index Data", dir="RR", style="dotted")