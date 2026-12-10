import graphviz
from graphviz import Digraph

# Create a directed graph
dot = Digraph('bluekiri_mlab_architecture')

# Set graph attributes
dot.attr(rankdir='TB')
dot.attr('node', shape='box')
dot.attr('node', style='rounded')
dot.attr('node', fontname='Arial')

# Define subgraphs for logical grouping
# 1. Client/Worker Layer
# 2. Application Layer (Backend)
# 3. Application Layer (Frontend)
# 4. Data & Coordination Layer
# 5. Infrastructure Layer

# --- Layer 1: Client/Worker Nodes ---
# Worker Service Node
worker_node = graphviz.Node(rank='last', label='Worker Node (Falcon API)', shape='box', style='rounded', fillcolor='lightblue')
# Dashboard Client Node
dashboard_client = graphviz.Node(rank='last', label='Dashboard Client (React/Redux)', shape='box', style='rounded', fillcolor='lightgreen')

# --- Layer 2: Backend Application (Flask Dashboard) ---
# Interactor Layer
interactor_layer = graphviz.Node(rank='1', label='Interactors (Business Logic)', shape='box', style='rounded', fillcolor='lightyellow')
# Controllers Layer
controller_layer = graphviz.Node(rank='2', label='Controllers (HTTP Handlers)', shape='box', style='rounded', fillcolor='lightyellow')
# Domain Layer
domain_layer = graphviz.Node(rank='3', label='Domain Layer (Entities/Interfaces)', shape='box', style='rounded', fillcolor='lightyellow')

# --- Layer 3: Frontend Application ---
# React Components
react_app = graphviz.Node(rank='1', label='React SPA (Components/Redux)', shape='box', style='rounded', fillcolor='lightgreen')
# Visualization Libraries
vis_js = graphviz.Node(rank='2', label='Vis.js (Graph/Timeline)', shape='box', style='rounded', fillcolor='lightgreen')

# --- Layer 4: Data & Coordination ---
# MongoDB
mongo_db = graphviz.Node(rank='2', label='MongoDB (Data Store)', shape='box', style='rounded', fillcolor='lightorange')
# ZooKeeper
zk_cluster = graphviz.Node(rank='2', label='Apache ZooKeeper Cluster (Coordination)', shape='box', style='rounded', fillcolor='lightorange')

# --- Layer 5: Infrastructure ---
# Docker/K8s
docker_container = graphviz.Node(rank='3', label='Docker Compose / Containers', shape='box', style='rounded', fillcolor='lightgrey')

# Add nodes to graph
dot.node(worker_node)
dot.node(dashboard_client)
dot.node(interactor_layer)
dot.node(controller_layer)
dot.node(domain_layer)
dot.node(react_app)
dot.node(vis_js)
dot.node(mongo_db)
dot.node(zk_cluster)
dot.node(docker_container)

# --- Add Edges (Connections) ---

# Worker Node to Domain (Singleton Model)
dot.edge(worker_node, domain_layer, label='Singleton Model Access', style='dashed')

# Dashboard Client to Interactors (via API)
dot.edge(dashboard_client, controller_layer, label='REST API Requests')

# Interactors to Domain
dot.edge(interactor_layer, domain_layer, label='Invoke Interface')

# Domain to MongoDB (Repository Pattern)
dot.edge(domain_layer, mongo_db, label='MongoEngine')

# Dashboard Client to Vis.js (Visualization)
dot.edge(react_app, vis_js, label='Render Graphs/Timeline')

# Dashboard Client to MongoDB (Direct Query for logs)
dot.edge(dashboard_client, mongo_db, label='Log Queries')

# Dashboard Client to ZooKeeper (Worker Discovery)
dot.edge(dashboard_client, zk_cluster, label='ZooKeeper Events')

# Interactors to ZooKeeper (Orchestration)
dot.edge(interactor_layer, zk_cluster, label='Worker Registration/Discovery')

# Domain to ZooKeeper (Worker Model Assignment)
dot.edge(domain_layer, zk_cluster, label='Update Worker Path')

# Worker Node to ZooKeeper (Health Check)
dot.edge(worker_node, zk_cluster, label='Poll for Health')

# Dashboard Client to Docker (Container Management)
dot.edge(dashboard_client, docker_container, label='Port Forwarding')

# Worker Node to Docker
dot.edge(worker_node, docker_container, label='Container Runtime')

# Domain to Docker (Deployment Context)
dot.edge(domain_layer, docker_container, label='Compose Service Def')

# --- Legend ---
legend = graphviz.Node(shape='plaintext', rank='last')
legend.set_label("""
Legend
----------
[Interactor] Business Logic Layer
[Controller] HTTP Request Handlers
[Domain] Entities & Interfaces
[Client] React Dashboard
[Worker] Microservice Node
[DB] MongoDB
[ZK] ZooKeeper Cluster
[Infra] Docker Compose
""")
dot.node(legend)

# Render
dot.render('bluekiri_mlab_view', format='png')