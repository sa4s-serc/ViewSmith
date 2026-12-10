from diagrams import Diagram, Cluster
from diagrams.aws.storage import S3
from diagrams.generic.database import VectorDB
from diagrams.k8s.compute import Pod, Deployment
from diagrams.generic.network import Gateway
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI
from diagrams.programming.flowchart import StartEnd, Process, Decision, Subroutine
from diagrams.generic.computing import Server
from diagrams import Direction

# Define the diagram
with Diagram(
    "Policy Guru Chatbot (Sabiduría Asegurada) Architecture",
    show=True,
    direction=Direction.TOP_DOWN,
    title="Policy Guru Chatbot - Microservices Architecture",
    width=10,
    height=10
):

    # --- Client Layer ---
    with Cluster("Client Layer"):
        user = Client("User")
        api_gateway = Gateway("API Gateway / Load Balancer")
        
        user >> api_gateway

    # --- Infrastructure & Deployment Layer ---
    with Cluster("Infrastructure & Deployment"):
        k8s_cluster = Cluster("Kubernetes Cluster (Docker Compose Orchestrated)")
        with k8s_cluster:
            
            # 1. Qdrant Service (Persistent)
            qdrant_pod = Pod("Qdrant Database Pod")
            qdrant_container = Container("Qdrant Vector DB (Persistent)")
            qdrant_pod >> qdrant_container
            
            # 2. App Service (Long Running)
            app_pod = Pod("App Service Pod")
            app_container = Container("Chainlit App Service")
            app_pod >> app_container
            
            # 3. Data Preloader (Ephemeral)
            preloader_pod = Pod("Data Preloader Pod (Ephemeral)")
            preloader_container = Container("Preloader Main.py")
            preloader_pod >> preloader_container
            
            # Internal K8s Networking
            qdrant_container << api_gateway
            app_container << api_gateway
            preloader_container << api_gateway

    # --- Application Logic Cluster ---
    with Cluster("Application Logic (App Service Internal)") as app_logic:
        
        # Core Interface
        chainlit_ui = FastAPI("Chainlit Interface")
        
        # Dependency Injection / Config
        config = Subroutine("Dependency Injection & Config")
        config >> chainlit_ui
        
        # Core Agent Logic
        agent_core = Python("agent_utils.py (Custom Agent)")
        chainlit_ui >> agent_core
        
        # Tools
        policy_search = Process("Policy Search Tool (Internal)")
        web_search = Process("Web Search Tool (External)")
        greeting = Process("Greeting Handler")
        
        agent_core >> policy_search
        agent_core >> web_search
        agent_core >> greeting
        
        # Feedback Loop
        feedback = Process("Feedback Loop (User Rating)")
        agent_core >> feedback
        feedback >> chainlit_ui

    # --- Data Preloader Logic Cluster ---
    with Cluster("Data Preloader Logic (Ephemeral)") as preloader_logic:
        
        orchestrator = Python("main.py (Orchestrator)")
        
        # Health Check
        health_check = Process("Health Check Service")
        orchestrator >> health_check
        
        # Decision: Is DB Ready?
        db_ready = Decision("Qdrant Ready?")
        health_check >> db_ready
        db_ready & True >> orchestrator
        
        # Processing Pipeline
        text_prep = Process("Text Normalization (NLP)")
        embedding_gen = Process("Embedding Generation")
        
        orchestrator >> text_prep >> embedding_gen
        
        # Output
        qdrant_write = Process("Push to Vector DB")
        embedding_gen >> qdrant_write
        qdrant_write >> qdrant_container

    # --- External Dependencies ---
    with Cluster("External Dependencies"):
        s3 = S3("AWS S3 Bucket")
        llm = External("LLM Provider (OpenAI/HF)")
        google = External("Google Search")
        
        preloader_container >> s3
        policy_search >> qdrant_container
        web_search >> google
        agent_core >> llm

    # --- Connections & Data Flow ---
    
    # User Flow
    user >> api_gateway
    api_gateway >> chainlit_ui
    
    # Agent Tools Flow
    policy_search >> qdrant_container
    web_search >> google
    greeting >> llm
    
    # Feedback Flow
    feedback >> chainlit_ui
    
    # Preloader Data Flow
    s3 >> orchestrator
    orchestrator >> text_prep
    text_prep >> embedding_gen
    embedding_gen >> qdrant_write
    qdrant_write >> qdrant_container
    
    # Health Check Flow
    health_check >> db_ready
    db_ready & True >> orchestrator

    # Styling
    qdrant_container._style = {"fillcolor": "lightblue", "fontcolor": "black"}
    app_container._style = {"fillcolor": "lightgreen", "fontcolor": "black"}
    preloader_container._style = {"fillcolor": "lightyellow", "fontcolor": "black"}
    agent_core._style = {"fillcolor": "palegoldenrod", "fontcolor": "black"}
    chainlit_ui._style = {"fillcolor": "goldenrod", "fontcolor": "black"}