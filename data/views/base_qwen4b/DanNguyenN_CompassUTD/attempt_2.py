from diagrams import Cloud, Box, Node, Shape, Diagram, Edge, Label
from diagrams.gcp.ml import VertexAI
from diagrams.gcp.compute import CloudRun
from diagrams.onprem.database import MongoDB
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Shell
from diagrams.generic.network import Internet
from diagrams.programming.library import LangChain
from diagrams.programming.language import Go
from diagrams.programming.framework import Flask
from diagrams.programming.framework import Django

# Define the architecture components based on the metadata

# Infrastructure Layer
cloud_provider = Cloud("Google Cloud Platform")
gcp_region = Box("Google Cloud Region", color="lightgray")
vertex_ai_model = Node("Vertex AI (PaLM 2/Bison)", shape="cloud", color="#ecf0f1")
cloud_run_service = CloudRun()

# Application Layer
fastapi_app = FastAPI()
backend_container = Node("Docker Container (FastAPI)", shape="cylinder", color="#27ae60")

# Core Logic Components
inference_class = Node("CompassInference (inference.py)", shape="module", color="#3498db")
agent_class = Node("CompassAgent (langchain/agent.py)", shape="module", color="#3498db")
toolkit_class = Node("Toolkit (langchain/toolkit.py)", shape="module", color="#3498db")
langchain_framework = Node("LangChain Framework", shape="library", color="#f1c40f")

# Security & Memory
security_filter = Node("Security Filter (Eliezer Persona)", shape="lock", color="#e74c3c")
memory_store = Node("MongoDB Atlas (ReadOnlySharedMemory)", shape="database", color="#2ecc71")

# Tools & External Sources
google_cse = Node("Google Custom Search Engine", shape="search", color="#9b59b6")
rmp_api = Node("RateMyProfessors API", shape="api", color="#9b59b6")
web_scraper = Node("Web Scraper (PDF/HTML)", shape="tool", color="#9b59b6")
prompt_engineering = Node("Security & Result Templates", shape="note", color="#27ae60")

# Client
client_device = Node("Student Client (Web UI)", shape="computer", color="#34495e")

# Connections and Dependencies
# Client to Backend
client_device >> fastapi_app
fastapi_app >> backend_container

# Backend to Infrastructure
backend_container >> cloud_run_service
cloud_run_service >> cloud_provider

# Backend to Core Logic
backend_container >> inference_class
inference_class >> agent_class
agent_class >> langchain_framework

# Security Flow within Agent
agent_class >> security_filter
security_filter >> agent_class

# Memory Integration
inference_class <- memory_store
agent_class <- memory_store

# Tool Integration
agent_class -.- toolkit_class
toolkit_class >> google_cse
toolkit_class >> rmp_api
toolkit_class >> web_scraper

# Model Interaction
agent_class >> vertex_ai_model

# Styling and Labels
# Add labels for specific functionalities
Label("Course Info Retrieval", position="left", fillcolor="white", fontname="Arial", fontsize=9).attach_to(google_cse)
Label("Professor Evaluation", position="right", fillcolor="white", fontname="Arial", fontsize=9).attach_to(rmp_api)
Label("Contextual Memory", position="top", fillcolor="white", fontname="Arial", fontsize=9).attach_to(memory_store)
Label("Security Filter (Jailbreak Protection)", position="bottom", fillcolor="white", fontname="Arial", fontsize=9).attach_to(security_filter)

# Render the diagram
Diagram("CompassUTD Architecture View", "Client-Server with Modular Tooling & Security", scale=0.8).render()