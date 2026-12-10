from diagrams import Diagram, Cluster
from diagrams.aws.computing import EC2, Lambda
from diagrams.aws.database import DynamoDB
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI
from diagrams.onprem.queue import Kafka
from diagrams.k8s.compute import Pod, Deployment
from diagrams.generic.network import Gateway
from diagrams.generic.database import VectorDB
from diagrams.programming.flowchart import StartEnd, Process, Decision
from diagrams import Direction

# Set diagram style
with Diagram(
    "Policy Guru Chatbot - Microservices Architecture",
    show=False,
    direction=Direction.TOP_DOWN,
    title="Policy Guru Chatbot (Sabiduría Asegurada) Architecture"
):
    
    # User Layer
    user_client = Client("User")
    
    # Edge & Access Layer
    with Cluster("Edge & Access Layer"):
        chainlit_app = FastAPI("Chainlit Interface (App Service)")
        chainlit_app._shape = "box"
        chainlit_app = chainlit_app
        
        # The main entry point handling sessions and UI
        main_service = EC2("App Service (Chainlit)")
        
        # Connect User to App
        user_client >> main_service

    # Microservices Core
    with Cluster("Microservices Core"):
        # 1. Data Preloader Service (Ephemeral)
        preloader_cluster = Cluster("Data Preloader Service (One-time Ingestion)")
        with preloader_cluster:
            preloader_main = Python("main.py (Orchestrator)")
            s3_bucket = S3("AWS S3 Bucket")
            health_check = Process("Health Check Service")
            db_ready = Decision("Qdrant Ready?")
            
            s3_bucket >> preloader_main
            preloader_main >> health_check
            health_check >> db_ready
            db_ready & True >> preloader_main
            
            # Data Processing Steps
            text_prep = Process("Text Normalization (NLP)")
            vector_gen = Process("Embedding Generation")
            
            preloader_main >> text_prep >> vector_gen >> preloader_main
            
            # Output to Vector DB
            qdrant_db = VectorDB("Qdrant Vector DB")
            preloader_main >> qdrant_db
            qdrant_db._style = {"fillcolor": "lightblue", "fontcolor": "black"}

        # 2. App Service Internal Logic
        with Cluster("App Service Internal Logic"):
            agent_core = Python("agent_utils.py (Custom Agent)")
            data_utils = Python("data_utils.py (DB Connectivity)")
            config_mgr = Process("Dependency Injection / Config")
            
            main_service >> config_mgr
            config_mgr >> agent_core
            config_mgr >> data_utils
            data_utils >> qdrant_db
            
            # Tool Orchestration
            policy_tool = Process("Policy Search Tool")
            web_tool = Process("Web Search Tool")
            greet_tool = Process("Greeting Handler")
            
            agent_core >> policy_tool
            agent_core >> web_tool
            agent_core >> greet_tool
            
            # Feedback Loop
            feedback_loop = Process("Feedback Loop (User Rating)")
            main_service << feedback_loop
            agent_core >> feedback_loop

    # Infrastructure & Deployment
    with Cluster("Infrastructure & Deployment"):
        k8s_cluster = Cluster("Kubernetes Cluster (Docker Compose Orchestration)")
        with k8s_cluster:
            pod_qdrant = Pod("Qdrant Pod")
            pod_preloader = Pod("Preloader Pod (Ephemeral)")
            pod_app = Pod("App Service Pod")
            
            qdrant_db == pod_qdrant
            pod_preloader == preloader_main
            pod_app == main_service
            
            # Network Policies implied by security
            api_gateway = Gateway("API Gateway / Load Balancer")
            api_gateway >> pod_app
            api_gateway >> pod_qdrant

    # External Dependencies
    with Cluster("External Dependencies"):
        llm_provider = External("LLM Provider (OpenAI/HF)")
        web_search = External("Google Search (External)")
        
        agent_core >> llm_provider
        web_tool >> web_search

    # Connect User to App
    user_client >> main_service

    # Styling
    main_service._style = {"fillcolor": "goldenrod", "fontcolor": "black"}
    qdrant_db._style = {"fillcolor": "lightblue", "fontcolor": "black"}
    preloader_main._style = {"fillcolor": "lightgreen", "fontcolor": "black"}
    agent_core._style = {"fillcolor": "lightyellow", "fontcolor": "black"}