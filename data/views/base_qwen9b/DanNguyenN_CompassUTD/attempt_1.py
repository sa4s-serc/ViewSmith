from diagrams import Diagram, Cluster
from diagrams.programming.web import FastAPI
from diagrams.storage import Database, MongoDB
from diagrams.onprem.database import MongoDB
from diagrams.onprem.ai import LLM, LargeLanguageModel
from diagrams.aws.ml import VertexAI, PredictionService
from diagrams.aws.security import IAM
from diagrams.onprem.cloud import Container
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.devops import Dockerfile
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.analytics import Grafana
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.security import Firewall
from diagrams.onprem.iac import Terraform
from diagrams.programming.flowchart import StartEnd, PredefinedProcess, RoundedRectangle
from diagrams.programming.flowchart import Decision, InputOutput
from diagrams import Block

# Set up the diagram
with Diagram("CompassUTD: AI University Assistant Architecture", show=False):

    # --- Architectural Layers ---
    
    # 1. Client & Edge Layer
    with Cluster("Client & Edge Layer"):
        Client = Block("Student", "Web Frontend", shape="cylinder")
        CDN = Block("CDN/S3", "Static Assets & Token Gen", shape="cylinder")
        API_WAF = Block("WAF", "Firewall/Security", shape="cylinder")
        
        # Flow: Student -> CDN -> WAF
        Client >> CDN
        CDN >> API_WAF

    # 2. API & Gateway Layer
    with Cluster("API & Gateway Layer"):
        FastAPI_Server = FastAPI("FastAPI", "main.py")
        Auth_Layer = Block("Auth", "Token Validation & Session Mgmt", shape="cylinder")
        
        API_WAF >> FastAPI_Server
        FastAPI_Server >- Auth_Layer  # Dependency/Flow

    # 3. Core Logic & Inference Layer (The Brains)
    with Cluster("Core Logic & Inference (ReAct Pattern)"):
        Inference_Engine = Block("CompassInference", "orchestrator (inference.py)", shape="rounded")
        
        # Safety Layer
        Filter_LLM = LargeLanguageModel("Filter LLM", "Persona: Eliezer Yudkowsky", shape="cylinder")
        
        # Reasoning Layer
        Agent_LLM = LargeLanguageModel("Agent LLM", "ZeroShotAgent", shape="cylinder")
        
        # Response Layer
        Result_LLM = LargeLanguageModel("Result LLM", "Persona: Bob", shape="cylinder")
        
        # Tool Registry
        Toolkit = Block("CompassToolkit", "Tool Adapter Layer", shape="cylinder")
        
        # Connections defining the ReAct flow
        Auth_LLM >> Filter_LLM
        Filter_LLM >> Agent_LLM
        Agent_LLM >> Toolkit
        Toolkit >> Agent_LLM  # Recursive loop for Act/Observation
        Agent_LLM >> Result_LLM
        Inference_Engine >- Filter_LLM
        Inference_Engine >- Agent_LLM
        Inference_Engine >- Result_LLM
        Inference_Engine >- Toolkit

    # 4. Tools & Data Access Layer
    with Cluster("Tools & Data Access"):
        # External Services
        Google_CSE = Block("Google CSE", "Course Catalog Search", shape="cylinder")
        RateMyProf = Block("RateMyProf", "Professor Ratings API", shape="cylinder")
        Web_Scraper = Block("Recursive Scraper", "HTML/PDF Extraction", shape="cylinder")
        
        # Internal Storage
        Chat_DB = MongoDB("MongoDB", "Chat History (Session Token)", shape="cylinder")
        Vector_DB = Block("Vertex AI", "Knowledge Base / RAG", shape="cylinder")
        
        # Relationships
        Toolkit >> Google_CSE
        Toolkit >> RateMyProf
        Toolkit >> Web_Scraper
        Agent_LLM >> Chat_DB
        Chat_DB >- Agent_LLM  # Context retrieval
        Toolkit >> Vector_DB  # For RAG/Context

    # 5. Infrastructure & Deployment Layer
    with Cluster("Infrastructure & Deployment (GCP)"):
        GCP_Region = Block("GCP Region", "Compute Engine/Cloud Run", shape="cylinder")
        Container_Env = Container("Container", "Dockerized FastAPI", shape="cylinder")
        Cloud_SQL = Database("Cloud SQL", "Schema Management", shape="cylinder")
        
        Terraform >> GCP_Region
        GCP_Region >- Container_Env
        Container_Env >- Chat_DB  # MongoDB on GCP
        Container_Env >- Vector_DB

    # --- Data Flow Arrows ---
    # Connect Client to API
    API_WAF >> FastAPI_Server
    
    # Connect API to Inference
    FastAPI_Server >> Inference_Engine
    
    # Connect Inference to Tools/DB
    Inference_Engine >> Chat_DB
    
    # Connect Tools to External Services
    Google_CSE >> Web_Scraper
    RateMyProf >> Web_Scraper

    # --- Styling & Annotations ---
    # Style specific components
    Inference_Engine.attr(
        fillcolor="#e1f5fe", 
        strokecolor="#01579b", 
        penwidth=2
    )
    
    Filter_LLM.attr(fillcolor="#ffccbc", strokecolor="#bf360c")
    Result_LLM.attr(fillcolor="#c8e6c9", strokecolor="#2e7d32")
    
    # Add Note for ReAct Pattern
    Inference_Engine.note("ReAct Pattern: Reason + Act Loop", penwidth=2)
    
    # Add Note for Security
    Filter_LLM.note("Safety Persona: Eliezer", penwidth=2)
    
    # Add Note for Statelessness
    Chat_DB.note("Key: URL-Safe Token", penwidth=2)

# Finalize
Diagram.__enter__()
Diagram.__exit__()