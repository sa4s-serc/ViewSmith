from diagrams.onprem import OnPrem
from diagrams.programming.framework import React, Redux, Vis
from diagrams.programming.framework import Flask, Falcon
from diagrams.onprem.database import MongoDB
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import ApacheNginx
from diagrams.onprem import ZooKeeper
from diagrams.onprem.container import Docker
from diagrams.programming.flowchart import StartEnd, Decision
from diagrams.programming.flowchart import InputOutput

# Create a directed graph
dot = digraph('bluekiri_mlab_architecture')

# Set graph attributes
dot.attr(rankdir='TB')
dot.attr('node', shape='box', style='filled')
dot.attr('node', fontname='Arial')
dot.attr('label', 'Bluekiri MLAB Architecture View')
dot.attr('labelloc', 't')
dot.attr('labelcolor', 'black')
dot.attr('edge', fontcolor='black')

# Define Subgraphs (Clusters) for logical grouping
# 1. Client Layer
client_cluster = Cluster("Client Layer")
client_cluster.add(React(label='React SPA (Dashboard)'))
client_cluster.add(Redux(label='Redux State Mgmt'))
client_cluster.add(Vis(label='Vis.js Graph/Timeline'))
dot.subgraph(client_cluster)

# 2. Infrastructure & Orchestration Layer
infra_cluster = Cluster("Infrastructure & Orchestration")
infra_cluster.add(ZooKeeper(label='Apache ZooKeeper'))
infra_cluster.add(Docker(label='Docker Compose/Containers'))
infra_cluster.add(ApacheNginx(label='Nginx Reverse Proxy'))
dot.subgraph(infra_cluster)

# 3. Backend Application Layer
backend_cluster = Cluster("Backend Application (Clean Arch)")
backend_cluster.add(Flask(label='Dashboard API (Flask)'))
backend_cluster.add(Falcon(label='Worker API (Falcon)'))
backend_cluster.add(StartEnd(label='Interactors'))
backend_cluster.add(StartEnd(label='Repositories'))
dot.subgraph(backend_cluster)

# 4. Data Layer
data_cluster = Cluster("Data & Coordination")
data_cluster.add(MongoDB(label='MongoDB (Primary)'))
data_cluster.add(Redis(label='Redis (Cache)'))
dot.subgraph(data_cluster)

# 5. ML Worker Layer
worker_cluster = Cluster("Worker Nodes")
worker_cluster.add(StartEnd(label='Model Singleton'))
worker_cluster.add(InputOutput(label='Inference Endpoint'))
dot.subgraph(worker_cluster)

# Add nodes to graph
dot.node(client_cluster)
dot.node(infra_cluster)
dot.node(backend_cluster)
dot.node(data_cluster)
dot.node(worker_cluster)

# --- Add Edges (Connections) ---

# Client to Infrastructure
dot.edge(client_cluster, infra_cluster, label='HTTPS Requests', style='dashed', constraint='true')

# Infrastructure to Backend
dot.edge(infra_cluster, backend_cluster, label='Reverse Proxy', style='dashed', constraint='true')

# Backend to Data
dot.edge(backend_cluster, data_cluster, label='MongoEngine (ODM)', style='dashed', constraint='true')
dot.edge(backend_cluster, data_cluster, label='Redis Cache', style='dashed', constraint='true')

# Backend to Infrastructure (ZooKeeper)
dot.edge(backend_cluster, infra_cluster, label='Worker Registration', style='dashed', constraint='true')

# Worker Nodes to Infrastructure (ZooKeeper)
dot.edge(worker_cluster, infra_cluster, label='Poll Health/Model', style='dashed', constraint='true')

# Worker Nodes to Database
dot.edge(worker_cluster, data_cluster, label='Model Storage', style='dashed', constraint='true')

# Monitoring connections
dot.edge(backend_cluster, data_cluster, label='Logs Collection', style='dotted', constraint='true')

# Render
dot.render('bluekiri_mlab_architecture', format='png')