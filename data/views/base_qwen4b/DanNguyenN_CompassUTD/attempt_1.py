from diagrams import Cluster, Cloud, Box, Node, Shape
from diagrams.aws.general import Client
from diagrams.k8s.controlplane import K8S
from diagrams.gcp.compute import GCE
from diagrams.aws.compute import AppRunner
from diagrams.onprem.database import MongoDB
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Shell
from diagrams.generic.network import Internet

# Define the architecture components based on the metadata
# Frontend Layer
frontend = Node("CompassUTD Web Interface", shape="X", color="#e67e22")
client = Client()

# Backend Layer (Containerized)
backend_cluster = Cluster("Google Cloud Run (Containerized Backend)", color="lightblue")

# FastAPI Application
fastapi_service = Node("FastAPI Backend", shape="service", color="#2980b9")

# Docker Container
docker_container = Node("Docker Container", shape="cylinder", color="#27ae60")

# Core Logic
inference_module = Node("CompassInference (inference.py)", shape="module", color="#3498db")
agent_module = Node("CompassAgent (agent.py)", shape="module", color="#3498db")
toolkit_module = Node("Toolkit (toolkit.py)", shape="module", color="#3498db")

# Security Layer
security_filter = Node("Security Filter (Gatekeeper)", shape="lock", color="#c0392b")
result_template = Node("Result Template (Advisor Bob)", shape="note", color="#27ae60")

# Data Acquisition Tools
google_search_tool = Node("Google Custom Search (tools/google_search.py)", shape="tool", color="#9b59b6")
rmp_tool = Node("RateMyProfessors Tool (tools/rate_my_professors.py)", shape="tool", color="#9b59b6")
text_extractor = Node("Text Extractor (webscrape/text_extractor.py)", shape="tool", color="#9b59b6")

# External Services & Memory
memory_db = Node("MongoDB Atlas (ReadOnlySharedMemory)", shape="database", color="#2ecc71")
vertex_ai = Node("Google Vertex AI (PaLM 2/Bison)", shape="cloud", color="#ecf0f1")

# Connections and Dependencies
frontend >> client >> fastapi_service
fastapi_service >> docker_container
docker_container >> backend_cluster

# Core Logic Flow
fastapi_service >> inference_module
inference_module >> security_filter
security_filter >> agent_module
agent_module >> vertex_ai
agent_module >> toolkit_module

# Tool Integration
toolkit_module >> google_search_tool
toolkit_module >> rmp_tool
toolkit_module >> text_extractor

# Memory Connection
inference_module <- memory_db
agent_module <- memory_db

# Output
agent_module >> result_template
result_template >> vertex_ai

# Render
Diagram("CompassUTD Architecture View", "Client-Server with Modular Tooling", scale=0.8).render()