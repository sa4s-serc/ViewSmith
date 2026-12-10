from diagrams import Box
from diagrams.programming.framework import NextJs, React, Flask, FastAPI
from diagrams.programming.language import TypeScript, Python, Bash
from diagrams.generic.virtualization import Docker
from diagrams.onprem.network import Nginx
from diagrams.onprem.queue import Celery
from diagrams.onprem.database import InfluxDB
from diagrams.generic.os import Linux
from diagrams.onprem.auth import OAuth2Proxy
from diagrams.aws.security import IAM
from diagrams.onprem.monitoring import Prometheus

# Define the main architecture box
pyjailbreak = Box("PyJailBreak Architecture View")

# Frontend Layer
frontend_node = NextJs()
frontend_node |= React()
frontend_node |= TypeScript()
frontend_node.l = "Frontend (Next.js + React)"
frontend_node.r = "TypeScript"

# Backend Core Layer
backend_node = Flask()
backend_node |= FastAPI()
backend_node |= Python()
backend_node.l = "Backend Core (Flask + FastAPI)"
backend_node.r = "Python Logic"

# Network & Infrastructure
network_node = Nginx()
network_node |= Docker()
network_node |= Linux()
network_node.l = "Infrastructure (Nginx + Docker + Linux)"
network_node.r = "uWSGI/Containerization"

# Authentication
auth_node = OAuth2Proxy()
auth_node.l = "Authentication"
auth_node.r = "OAuth2 Proxy"

# Data & Processing
data_node = InfluxDB()
data_node |= Celery()
data_node.l = "Data & Processing"
data_node.r = "Time-Series DB + Task Queue"

# Security
security_node = IAM()
security_node.l = "Security Management"
security_node.r = "IAM/Access Control"

# Emulation Mode
emulation_node = Box("Emulated Mode")
emulation_node.l = "Simulated Targets"
emulation_node.r = "Safe Testing"

# Connections
# Frontend to Backend
pyjailbreak >> frontend_node >> backend_node

# Backend to Infrastructure
backend_node >> network_node
backend_node >> auth_node
backend_node >> data_node
backend_node >> security_node

# Emulation Override
backend_node >> emulation_node

# External Client
external_client = Box("External User")
external_client >> frontend_node
external_client << backend_node
external_client << emulation_node

pyjailbreak << frontend_node
pyjailbreak >> backend_node
pyjailbreak >> network_node