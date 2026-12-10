from diagrams import Diagram, Container, Application, Edge
from diagrams.onprem.client import Browser
from diagrams.k8s.controlplane import Ingress
from diagrams.k8s.compute import Deployment, StatefulSet
from diagrams.onprem.database import MongoDB, Redis
from diagrams.onprem.search import Elasticsearch
from diagrams.onprem.logging import Fluentd, Kibana
from diagrams.onprem.queue import Celery
from diagrams.programming.framework import Flask, React
from diagrams.onprem.devops import KubernetesSecret
from diagrams.onprem.iac import DockerCompose
from diagrams.onprem.ci import BitbucketPipelines
from diagrams.onprem.network import LoadBalancer
from diagrams.generic.os import Linux
from diagrams import BoxStyle, LabelStyle, NodeStyle

with Diagram(
    "Arclytics SimCCT - Microservices & Observability Architecture",
    show=False,
    direction="TB"
):
    # Client Layer
    clients = Browser("User Browser\n(React SPA)")
    
    # Edge/Network Layer
    ingress = Ingress("K8s Ingress\n(SSL Termination)")
    lb = LoadBalancer("External Load Balancer")

    # Application Layer (Microservices)
    sim_service = Deployment("simcct\n(Simulation Service)\n(Flask API)", Linux)
    analytics_service = Deployment("arclytics\n(Analytics & Auth)\n(Flask API)", Linux)
    worker = Deployment("celery-worker\n(Task Processor)", Linux)
    
    # Frontend Deployment
    frontend = Deployment("React Frontend\n(Redux, State Mgmt)", Linux)

    # Data Layer (Persistent Storage)
    mongo = StatefulSet("MongoDB\n(Users, Alloys, Simulations)", Linux)
    elasticsearch = StatefulSet("Elasticsearch\n(Logs & APM)", Linux)
    
    # Cache & Queue
    redis = Deployment("Redis\n(Sessions, Cache, Broker)", Linux)

    # DevOps & Observability
    fluentd = Deployment("Fluentd\n(Log Aggregator)", Linux)
    kibana = Deployment("Kibana\n(Logs & APM Dashboard)", Linux)
    dask = Deployment("Dask\n(Distributed Compute)", Linux)

    # Infrastructure (K8s Abstraction)
    k8s_cluster = Box("Google Kubernetes Engine (GKE)\n Minikube (Dev)", NodeStyle(
        fill="#2196F3",
        stroke="#1565C0",
        stroke_width=2
    ))

    # Connections
    # Client to Edge
    clients >> ingress
    ingress >> lb

    # Edge to Apps (Inside K8s)
    ingress >> frontend
    ingress >> sim_service
    ingress >> analytics_service

    # Internal Service Communication
    sim_service >> worker
    analytics_service >> worker
    frontend >> sim_service
    frontend >> analytics_service
    
    # Dask Integration
    sim_service >> dask
    worker >> dask

    # Data Persistence
    sim_service >> mongo
    analytics_service >> mongo
    worker >> redis
    sim_service << redis  # Cache reads
    analytics_service << redis  # Session reads

    # Observability Pipeline
    sim_service >> fluentd
    analytics_service >> fluentd
    worker >> fluentd
    frontend >> fluentd
    
    fluentd >> elasticsearch
    elasticsearch >> kibana
    
    # APM Integration
    kibana - LabelStyle(text="APM Tracing") -> analytics_service
    kibana - LabelStyle(text="Log Aggregation") -> sim_service

    # Development & CI/CD (External Context)
    devops = Deployment("Bitbucket Pipelines\n& GCP Build", NodeStyle(fill="#FF9800"))
    docker = DockerCompose("Docker Compose\n(Dev/Prod Images)", NodeStyle(fill="#009688"))
    
    devops - LabelStyle(text="Build & Push") -> docker
    docker - LabelStyle(text="Image Deployment") -> k8s_cluster
    k8s_cluster - LabelStyle(text="Secrets Injection") -> mongo
    k8s_cluster - LabelStyle(text="Secrets Injection") -> elasticsearch
    k8s_cluster - LabelStyle(text="Secrets Injection") -> redis

    # Styles
    mongo.apply(NodeStyle(fill="#4CAF50", stroke="#2E7D32"))
    redis.apply(NodeStyle(fill="#FF5722", stroke="#BF360C"))
    elasticsearch.apply(NodeStyle(fill="#FFC107", stroke="#FFA000"))
    clients.apply(NodeStyle(shape="box", fill="#FFF"))
    k8s_cluster.apply(NodeStyle(shape="box", fill="#E3F2FD", stroke="#1976D2"))