from diagrams import Diagram, Node, SubGraph
from diagrams.onprem.client import Browser
from diagrams.aws.compute import Kubernetes
from diagrams.k8s.controlplane import Ingress
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.database import MongoDB, RedisCache
from diagrams.onprem.search import Elasticsearch
from diagrams.onprem.logging import Fluentd
from diagrams.onprem.monitoring import Kibana
from diagrams.onprem.queue import Celery
from diagrams.onprem.iac import DockerCompose
from diagrams.onprem.devops import KubernetesSecret
from diagrams.programming.framework import Flask
from diagrams.generic.os import Linux
from diagrams.generic.compute import DistributedComputer
from diagrams.onprem.ci import BitbucketPipelines
from diagrams.generic.os import Ubuntu

with Diagram(
    "Arclytics SimCCT - Microservices & Observability Architecture",
    show=False,
    direction="TB",
    title="Scientific Simulation Platform (ANSTO)"
):
    # --- Client Layer ---
    users = SubGraph("Clients", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        browser = Browser("User Browser\n(React SPA)", NodeStyle(shape="box", fill="#E3F2FD", stroke="#1976D2"))

    # --- Edge & Network Layer ---
    edge_layer = SubGraph("Edge & Network", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        lb = LoadBalancer("External Load Balancer", NodeStyle(shape="box", fill="#FFCCBC", stroke="#D84315"))
        ingress = Ingress("K8s Ingress\n(SSL Termination)", NodeStyle(shape="box", fill="#FFCCBC", stroke="#D84315"))

    # --- Infrastructure (Kubernetes) ---
    k8s_infra = SubGraph("Infrastructure (GKE/Minikube)", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        cluster = Kubernetes("Cluster\n(GKE/Minikube)", NodeStyle(shape="box", fill="#E3F2FD", stroke="#1976D2", stroke_width=2))
        secrets = KubernetesSecret("Secrets Management", NodeStyle(fill="#BBDEFB"))
        docker_registry = Node("Docker Registry\n(GCR)", NodeStyle(fill="#009688", shape="cylinder"))

    # --- Application Microservices (Flask) ---
    app_layer = SubGraph("Application Microservices", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        sim_service = Deployment("simcct\n(Simulation Service)\n(Flask API)", Linux, NodeStyle(fill="#4CAF50", stroke="#2E7D32"))
        analytics_service = Deployment("arclytics\n(Analytics & Auth)\n(Flask API)", Linux, NodeStyle(fill="#4CAF50", stroke="#2E7D32"))
        celery_worker = Deployment("celery-worker\n(Task Processor)", Linux, NodeStyle(fill="#607D8B", stroke="#455A64"))

    # --- Distributed Computing ---
    compute_layer = SubGraph("Distributed Computing", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        dask = DistributedComputer("Dask\n(Distributed Workers)", NodeStyle(fill="#2196F3", stroke="#1565C0"))

    # --- Data Layer ---
    data_layer = SubGraph("Data Layer", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        mongo = StatefulSet("MongoDB\n(Users, Alloys, Simulations)", Linux, NodeStyle(fill="#4CAF50", stroke="#2E7D32"))
        elasticsearch = StatefulSet("Elasticsearch\n(Logs & APM)", Linux, NodeStyle(fill="#FFC107", stroke="#FFA000"))
        redis = RedisCache("Redis\n(Sessions, Cache, Broker)", Linux, NodeStyle(fill="#FF5722", stroke="#BF360C"))

    # --- Observability Stack (EFK) ---
    observability_layer = SubGraph("Observability (EFK)", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        fluentd = DaemonSet("Fluentd\n(Log Aggregator)", Linux, NodeStyle(fill="#9C27B0", stroke="#7B1FA2"))
        kibana = DaemonSet("Kibana\n(Dashboards & APM)", Linux, NodeStyle(fill="#9C27B0", stroke="#7B1FA2"))

    # --- CI/CD & DevOps ---
    devops_layer = SubGraph("CI/CD & DevOps", NodeStyle(shape="box", fill="#FFF", stroke="#333")):
        ci_cd = Deployment("Bitbucket Pipelines\n& GCP Build", NodeStyle(fill="#FF9800", stroke="#EF6C00"))
        jupyter = Deployment("Jupyter Notebooks\n(EDA & Analysis)", NodeStyle(fill="#FFEB3B", stroke="#FBC02D"))

    # --- Connections ---

    # Client Flow
    browser >> ingress
    ingress >> lb
    lb >> sim_service
    lb >> analytics_service

    # Service Communication
    sim_service >> analytics_service
    analytics_service >> sim_service
    sim_service >> celery_worker
    analytics_service >> celery_worker

    # Dask Integration for Heavy Computing
    sim_service >> dask
    celery_worker >> dask

    # Data Persistence
    sim_service >> mongo
    analytics_service >> mongo
    celery_worker >> redis
    sim_service << redis
    analytics_service << redis

    # Observability Pipeline
    sim_service >> fluentd
    analytics_service >> fluentd
    celery_worker >> fluentd
    dask >> fluentd
    
    fluentd >> elasticsearch
    elasticsearch >> kibana

    # DevOps Pipeline
    ci_cd >> docker_registry
    docker_registry >> cluster
    cluster >> sim_service
    cluster >> analytics_service
    cluster >> mongo
    cluster >> elasticsearch
    cluster >> redis

    # Development & Analysis
    jupyter >> mongo
    jupyter >> elasticsearch
    jupyter << analytics_service

    # Kubernetes Resources
    sim_service << cluster
    analytics_service << cluster
    mongo << cluster
    elasticsearch << cluster
    redis << cluster
    fluentd << cluster
    kibana << cluster
    celery_worker << cluster
    dask << cluster

    # Styles
    browser.apply(NodeStyle(shape="box", fill="#FFF"))
    cluster.apply(NodeStyle(shape="box", fill="#E3F2FD", stroke="#1976D2"))
    mongo.apply(NodeStyle(fill="#4CAF50", stroke="#2E7D32"))
    redis.apply(NodeStyle(fill="#FF5722", stroke="#BF360C"))
    elasticsearch.apply(NodeStyle(fill="#FFC107", stroke="#FFA000"))
    kibana.apply(NodeStyle(fill="#9C27B0", stroke="#7B1FA2"))
    dask.apply(NodeStyle(fill="#2196F3", stroke="#1565C0"))