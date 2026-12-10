from diagrams import Cluster, Cloud, Server, Database, Network, App
from diagrams.aws.general import Client, Server as AwsServer, Database as AwsDatabase, Network as AwsNetwork
from diagrams.azure.general import Azure, AzureAppService, AzureStorageAccount
from diagrams.onprem.queue import ApacheKafka, ActiveMQ
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.database import MongoDB, MySQL
from diagrams.onprem.certificates import LetEncrypt
from diagrams.onprem.container import Docker
from diagrams.gcp.ml import AutoML, VertexAI
from diagrams.onprem.network import ApacheNginx, ApacheZookeeper
from diagrams.programming.framework import Flask, React, FastAPI
from diagrams.onprem.iac import DockerCompose, Terraform
from diagrams.onprem.vcs import Github
from diagrams.onprem.workspace import VisualStudio
import graphviz

# Create a directed graph
dot = digraph('bluekiri_mlab_architecture')

# Set graph attributes
dot.attr(rankdir='TB')
dot.attr('node', shape='box', style='rounded')
dot.attr('node', fontname='Arial')
dot.attr('label', 'Bluekiri MLAB Architecture View')
dot.attr('labelloc', 't')

# Define Subgraphs (Clusters) for logical grouping
# 1. Client Layer
client_cluster = Cluster("Client Layer")
client_cluster.add(Client(label='Admin Dashboard (React/Redux)'))
client_cluster.add(Cloud(label='Web Browser'))
dot.subgraph(client_cluster)

# 2. Infrastructure & Orchestration Layer
infra_cluster = Cluster("Infrastructure & Orchestration")
infra_cluster.add(Docker(label='Docker Compose/Containers'))
infra_cluster.add(ApacheZookeeper(label='Apache ZooKeeper Cluster'))
infra_cluster.add(Terraform(label='Infrastructure as Code'))
infra_cluster.add(ApacheNginx(label='Nginx Reverse Proxy'))
infra_cluster.add(LetEncrypt(label='SSL/TLS Certificates'))
infra_cluster.add(ApacheKafka(label='Message Queue (Optional)'))
dot.subgraph(infra_cluster)

# 3. Backend Application Layer (Flask Dashboard)
backend_cluster = Cluster("Backend Application (Flask Dashboard)")
backend_cluster.add(Flask(label='Flask App (Dashboard)'))
backend_cluster.add(Flask(label='Flask App (Worker API)'))
backend_cluster.add(Prometheus(label='Prometheus (Metrics)'))
backend_cluster.add(Grafana(label='Grafana (Monitoring)'))
backend_cluster.add(MongoDB(label='MongoDB (Data Store)'))
dot.subgraph(backend_cluster)

# 4. Data Layer
data_cluster = Cluster("Data & Coordination Layer")
data_cluster.add(MongoDB(label='MongoDB (Primary DB)'))
data_cluster.add(Redis(label='Redis (Cache/Session)'))
data_cluster.add(ApacheKafka(label='Event Bus/Kafka'))
dot.subgraph(data_cluster)

# 5. ML & AI Layer
ml_cluster = Cluster("ML & AI Layer")
ml_cluster.add(AutoML(label='AutoML/Model Training'))
ml_cluster.add(VertexAI(label='Model Serving Endpoint'))
ml_cluster.add(AwsServer(label='Model Worker Nodes (Falcon/Python)'))
dot.subgraph(ml_cluster)

# Add nodes to graph
dot.node(client_cluster)
dot.node(infra_cluster)
dot.node(backend_cluster)
dot.node(data_cluster)
dot.node(ml_cluster)

# --- Add Edges (Connections) ---

# Client to Nginx
dot.edge(client_cluster, infra_cluster, label='HTTPS Requests', style='dashed')

# Nginx to Backend
dot.edge(infra_cluster, backend_cluster, label='Reverse Proxy', style='dashed')

# Backend to Database
dot.edge(backend_cluster, data_cluster, label='MongoEngine (ODM)', style='dashed')

# Backend to Redis
dot.edge(backend_cluster, data_cluster, label='Cache/Session', style='dashed')

# Backend to ZooKeeper (Orchestration)
dot.edge(backend_cluster, infra_cluster, label='Worker Registration/Discovery', style='dashed')

# Worker Nodes to ZooKeeper
dot.edge(ml_cluster, infra_cluster, label='Poll for Health/Model', style='dashed')

# Worker Nodes to Database
dot.edge(ml_cluster, data_cluster, label='Model Storage', style='dashed')

# ML Layer to AutoML
dot.edge(ml_cluster, ml_cluster, label='Model Training & Deployment', style='dashed')

# Monitoring connections
dot.edge(backend_cluster, infra_cluster, label='Prometheus Metrics', style='dashed')
dot.edge(backend_cluster, infra_cluster, label='Grafana Dashboards', style='dashed')

# Render
dot.render('bluekiri_mlab_architecture', format='png')