from diagrams import Cloud
from diagrams.aws.compute import EC2Instance, Lambda
from diagrams.aws.network import ELB, CloudFront
from diagrams.programming.framework import Flask, FastAPI
from diagrams.programming.language import TypeScript, Python, Bash
from diagrams.generic.virtualization import Docker
from diagrams.onprem.network import Nginx
from diagrams.onprem.queue import Celery
from diagrams.onprem.database import InfluxDB, Cassandra
from diagrams.generic.os import Linux
from diagrams.onprem.auth import OAuth2Proxy
from diagrams.aws.security import IAM
from diagrams.onprem.monitoring import Prometheus
from diagrams.programming.framework import NextJs, Redux
from diagrams.onprem.database import PostgreSQL

# Main Architecture Container
pyjailbreak = Cloud("PyJailBreak Architecture")

# Frontend Layer (Next.js, Redux, TypeScript)
frontend_group = NextJs()
frontend_group |= Redux()
frontend_group |= TypeScript()
frontend_group.l = "Frontend (Next.js + Redux)"
frontend_group.r = "React/TypeScript UI"
frontend_group.color = "#0000FF"

# Backend Core (Flask, Python, uWSGI logic)
backend_core = Flask()
backend_core |= Python()
backend_core |= Bash()
backend_core.l = "Backend Core (Flask + Python)"
backend_core.r = "Payload Logic & Socket Handling"
backend_core.color = "#FF0000"

# Network & Infrastructure Layer (Nginx, Docker, EC2, uWSGI)
infra_layer = Cloud("Infrastructure Stack")
infra_layer |= Nginx()
infra_layer |= Docker()
infra_layer |= Linux()
infra_layer |= EC2Instance()
infra_layer.l = "Infrastructure (Nginx + Docker)"
infra_layer.r = "High-Concurrency uWSGI/EC2"
infra_layer.color = "#008000"

# Authentication & Security (IAM, OAuth2)
security_layer = Cloud("Security & Auth")
security_layer |= IAM()
security_layer |= OAuth2Proxy()
security_layer.l = "Security (IAM + OAuth2)"
security_layer.r = "Access Control"
security_layer.color = "#FFA500"

# Data & Processing Layers
data_layer = Cloud("Data & Processing")
data_layer |= InfluxDB()
data_layer |= Cassandra()
data_layer |= PostgreSQL()
data_layer |= Celery()
data_layer.l = "Data & Async Processing"
data_layer.r = "Logs + Results + Task Queue"
data_layer.color = "#FF00FF"

# External Client
external_client = Cloud("External Client")
external_client.l = "Scanner User"
external_client.r = "Interactive Interface"
external_client.color = "#808080"

# Connections
# External Client -> Frontend -> Backend Core
pyjailbreak >> external_client >> frontend_group >> backend_core

# Infrastructure & Security Integration
pyjailbreak >> infra_layer
pyjailbreak >> security_layer
pyjailbreak >> data_layer

# Backend Core -> Infrastructure (Deployment)
backend_core >> infra_layer

# Backend Core -> Security & Data
backend_core >> security_layer
backend_core >> data_layer

# Frontend -> Data (State/Logs)
frontend_group >> data_layer

# Network Layer -> Frontend (Proxying)
infra_layer >> frontend_group