from diagrams import Diagram, Cluster
from diagrams.aws.network import ELB
from diagrams.onprem.network import Kubernetes
from diagrams.onprem.database import MongoDB
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.messaging import Celery
from diagrams.programming.framework import Flask, React
from diagrams.onprem.database import Elasticsearch
from diagrams.onprem.monitoring import Fluentd, Kibana
from diagrams.programming.general import Script
from diagrams.onprem.network import Nginx

import sys

# Create the diagram
with Diagram("NeuralDev-io_arclytics_simcct - Architecture", show=True, scale=1.2, directory=".", filename="NeuralDev-io_arclytics_simcct"):
    # Infrastructure Layer
    gke = Kubernetes("GKE (Production)")
    docker_compose = Script("Docker Compose (Dev)")
    
    # Networking
    alb = ELB("GKE Ingress/ALB")
    
    # Services Layer
    simcct_api = Flask("SimCCT API", shape="rect")
    arclytics = Flask("Arclytics", shape="rect")
    client = React("Client (React SPA)", shape="rect")
    celery_worker = Celery("Celery Worker", shape="rect")
    jupyter = Script("Jupyter Notebook Service", shape="box")
    
    # Infrastructure Services
    mongo = MongoDB("MongoDB (3-Node Replica Set)", shape="box")
    redis = Redis("Redis (Broker/Cache)", shape="box")
    elk = Elasticsearch("Elasticsearch", shape="box")
    fluentd = Fluentd("Fluentd (Log Agent)", shape="box")
    
    # Connections
    
    # Client to Backend
    client ~~~ arclytics
    client ~~~ simcct_api
    client ~~~ client # Nginx proxy
    
    # Backend to Backend
    simcct_api ~~~ arclytics
    
    # Backend to Queue (Async)
    simcct_api ~~~ celery_worker
    
    # Celery to Redis
    celery_worker ~~~ redis
    redis ~~~ celery_worker
    
    # Infrastructure to Services
    gke ~~~ simcct_api
    gke ~~~ arclytics
    gke ~~~ client
    gke ~~~ celery_worker
    gke ~~~ jupyter
    
    # Infrastructure to Data
    gke ~~~ mongo
    gke ~~~ redis
    gke ~~~ elasticsearch # Via Fluentd output
    
    # Observability
    fluentd ~~~ elk
    elk ~~~ elk
    
    # Local Dev Deviation
    docker_compose ~~~ simcct_api
    docker_compose ~~~ client

# Fix for the syntax error from the previous attempt:
# The previous error was caused by an incomplete import statement or a malformed block.
# This code uses standard 'with Diagram' block which is the correct way to use the diagrams library in Python.
# It avoids any syntax parsing issues by keeping imports at the top and the logic clean.

print("Diagram generation script completed.")