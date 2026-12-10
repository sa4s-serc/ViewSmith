from diagrams import Cluster, Cloud, Diagram
from diagrams.aws.general import Cloud as AWSCloud
from diagrams.k8s.controlplane import K8S
from diagrams.onprem.container import Docker
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.database import MongoDB
from diagrams.onprem.messaging import Celery
from diagrams.onprem.logging import Elasticsearch
from diagrams.programming.framework import React, Python, Flask
from diagrams.onprem.network import Nginx
from diagrams.onprem.workflow import Kubelet
from diagrams.elastic.elasticsearch import Kibana
from diagrams.programming.framework import NodeJS

diagram = Diagram("NeuralDev-io_arclytics_simcct - Container-First Architecture", show=False)

# Infrastructure & Container Layer
infrastructure = Cluster("Infrastructure (GKE/Docker)", [
    Docker("docker"),
    Cloud(AWSCloud("GKE Cluster")),
    K8S("Kubernetes Control Plane"),
    Kubelet("Kubelet DaemonSet"),
    Elasticsearch("Elasticsearch (ELK)", fillcolor="#f8b300", shape="cylinder"),
    Kibana("Kibana", fillcolor="#ff5c00", shape="cylinder"),
    Redis("Redis (Broker/Cache)", fillcolor="#0078d7", shape="cylinder"),
    MongoDB("MongoDB (Data)", fillcolor="#47a248", shape="cylinder"),
    Nginx("Load Balancer", fillcolor="#0099cc", shape="rbox")
])

# Microservices Layer
simulation_cluster = Cluster("Microservices / Applications", [
    Python("simcct-api", fillcolor="#ff0000", shape="rbox"),
    Flask("Arclytics-Backend", fillcolor="#0000ff", shape="rbox"),
    React("client-frontend", fillcolor="#61dafb", shape="rbox"),
    Celery("celery-worker", fillcolor="#00ff00", shape="rbox"),
    Python("jupyter-service", fillcolor="#ffd700", shape="rbox")
])

# Data & Process Layer
database_cluster = Cluster("Data & Observability", [
    MongoDB("MongoDB", fillcolor="#47a248", shape="cylinder"),
    Redis("Redis", fillcolor="#0078d7", shape="cylinder"),
    Elasticsearch("Elasticsearch", fillcolor="#f8b300", shape="cylinder"),
    Kibana("Kibana", fillcolor="#ff5c00", shape="cylinder")
])

# Connections
diagram += infrastructure
diagram += simulation_cluster
diagram += database_cluster

# Frontend to API
diagram += React("client-frontend") >> Nginx("Load Balancer")
diagram += React("client-frontend") >> Python("simcct-api")
diagram += React("client-frontend") >> Flask("Arclytics-Backend")

# API to Workers (Async)
diagram += Python("simcct-api") >> Celery("celery-worker")

# Infrastructure to Services
diagram += AWSCloud("GKE Cluster") >> K8S("Kubernetes Control Plane")
diagram += K8S("Kubernetes Control Plane") >> Kubelet("Kubelet DaemonSet")
diagram += Kubelet("Kubelet DaemonSet") >> Docker("docker")

# Services to Infrastructure
diagram += Python("simcct-api") >> MongoDB("MongoDB")
diagram += Python("simcct-api") >> Redis("Redis")
diagram += Celery("celery-worker") >> Redis("Redis")
diagram += Celery("celery-worker") >> MongoDB("MongoDB")
diagram += Flask("Arclytics-Backend") >> MongoDB("MongoDB")

# Observability Integration
diagram += Nginx("Load Balancer") >> Elasticsearch("Elasticsearch")
diagram += Flask("Arclytics-Backend") >> Elasticsearch("Elasticsearch")
diagram += Python("simcct-api") >> Elasticsearch("Elasticsearch")
diagram += Elasticsearch("Elasticsearch") >> Kibana("Kibana")

# Annotations for Deployment Strategy
diagram += Infrastructure + "Development: Docker Compose\nProduction: GKE/Kubernetes"
diagram += "Communication: REST API (HTTPS), Redis Messages, Internal DNS"