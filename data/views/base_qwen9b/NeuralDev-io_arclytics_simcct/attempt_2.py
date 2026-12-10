from diagrams import Diagram, NodeStyle, LabelStyle
from diagrams.onprem.client import Browser
from diagrams.k8s.controlplane import Ingress
from diagrams.k8s.compute import Deployment, StatefulSet, DaemonSet
from diagrams.onprem.database import MongoDB
from diagrams.onprem.search import Elasticsearch
from diagrams.onprem.logging import Fluentd
from diagrams.onprem.monitoring import Kibana
from diagrams.onprem.queue import Redis
from diagrams.onprem.iac import DockerCompose
from diagrams.programming.framework import Flask, React
from diagrams.onprem.devops import KubernetesSecret
from diagrams.onprem.ci import BitbucketPipelines
from diagrams.onprem.network import LoadBalancer
from diagrams.generic.os import Linux
from diagrams.k8s.compute import CronJob

with Diagram(
    "Arclytics SimCCT - Microservices & Observability Architecture",
    show=False,
    direction="TB",
    title="Scientific Simulation Platform (ANSTO)"
):
    # --- Infrastructure Context ---
    k8s_cluster = Node(
        "Google Kubernetes Engine (GKE)\n Minikube (Dev)",
        NodeStyle(shape="box", fill="#E3F2FD", stroke="#1976D2", stroke_width=2)
    )
    
    # --- Client Layer ---
    clients = Browser("User Browser\n(React SPA)", NodeStyle(shape="box", fill="#FFF"))

    # --- Edge & Network Layer ---
    lb = LoadBalancer("External Load Balancer", NodeStyle(fill="#FF9800"))
    ingress = Ingress("K8s Ingress\n(SSL Termination)", NodeStyle(fill="#FF9800"))

    # --- Application Microservices (Flask) ---
    sim_service = Deployment("simcct\n(Simulation Service)\n(Flask API)", Linux, NodeStyle(fill="#4CAF50"))
    analytics_service = Deployment("arclytics\n(Analytics & Auth)\n(Flask API)", Linux, NodeStyle(fill="#4CAF50"))
    worker = Deployment("celery-worker\n(Task Processor)", Linux, NodeStyle(fill="#607D8B"))
    dask = Deployment("Dask\n(Distributed Compute)", Linux, NodeStyle(fill="#2196F3"))
    
    # --- Data Layer ---
    mongo = StatefulSet("MongoDB\n(Users, Alloys, Simulations)", Linux, NodeStyle(fill="#4CAF50"))
    elasticsearch = StatefulSet("Elasticsearch\n(Logs & APM)", Linux, NodeStyle(fill="#FFC107"))
    
    # --- Cache & Messaging ---
    redis = Deployment("Redis\n(Sessions, Cache, Broker)", Linux, NodeStyle(fill="#FF5722"))

    # --- Observability Stack (EFK) ---
    fluentd = DaemonSet("Fluentd\n(Log Aggregator)", Linux, NodeStyle(fill="#9C27B0"))
    kibana = DaemonSet("Kibana\n(Dashboards & APM)", Linux, NodeStyle(fill="#9C27B0"))

    # --- CI/CD & DevOps ---
    ci_cd = Deployment("Bitbucket Pipelines\n& GCP Build", NodeStyle(fill="#FF9800"))
    docker_registry = Deployment("Docker Registry\n(GCR)", NodeStyle(fill="#009688"))

    # --- Development Tools ---
    jupyter = Deployment("Jupyter Notebooks\n(EDA & Analysis)", NodeStyle(fill="#FFEB3B"))

    # --- Connections ---
    
    # Client Flow
    clients >> ingress
    ingress >> lb
    lb >> sim_service
    lb >> analytics_service

    # Service Communication
    sim_service >> analytics_service
    analytics_service >> sim_service
    sim_service >> worker
    analytics_service >> worker
    
    # Dask Integration for Heavy Computing
    sim_service >> dask
    worker >> dask

    # Data Persistence
    sim_service >> mongo
    analytics_service >> mongo
    worker >> redis
    sim_service << redis
    analytics_service << redis

    # Observability Pipeline
    sim_service >> fluentd
    analytics_service >> fluentd
    worker >> fluentd
    frontend >> fluentd
    
    fluentd >> elasticsearch
    elasticsearch >> kibana

    # DevOps Pipeline
    ci_cd >> docker_registry
    docker_registry >> k8s_cluster
    k8s_cluster >> sim_service
    k8s_cluster >> analytics_service
    k8s_cluster >> mongo
    k8s_cluster >> elasticsearch
    k8s_cluster >> redis

    # Development & Analysis
    jupyter >> mongo
    jupyter >> elasticsearch
    jupyter << analytics_service

    # Styles
    clients.apply(NodeStyle(shape="box", fill="#FFF"))
    k8s_cluster.apply(NodeStyle(shape="box", fill="#E3F2FD", stroke="#1976D2"))
    mongo.apply(NodeStyle(fill="#4CAF50", stroke="#2E7D32"))
    redis.apply(NodeStyle(fill="#FF5722", stroke="#BF360C"))
    elasticsearch.apply(NodeStyle(fill="#FFC107", stroke="#FFA000"))
    kibana.apply(NodeStyle(fill="#9C27B0", stroke="#7B1FA2"))