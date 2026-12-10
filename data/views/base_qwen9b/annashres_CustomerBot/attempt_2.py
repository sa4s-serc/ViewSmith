from diagrams import Diagram, Node, SubGraph
from diagrams.onprem.security import Firewall
from diagrams.onprem.database import Database
from diagrams.programming.language import NodeJS
from diagrams.generic.net import RestAPI
from diagrams.aws.storage import S3
from diagrams.aws.compute import Lambda
from diagrams.programming.framework import Flask
from diagrams.aiml import NLP
from diagrams import Cluster

with Diagram("MAAV-1 Enterprise Conversation Bot Architecture", show=False, direction="TB"):

    # --- External Actors & Channels ---
    with Cluster("External Channels"):
        user = Node("Enterprise Employee", shape="person")
        teams = Node("Microsoft Teams / Chat", shape="cylinder", folder="Channel")
        email = Node("Email Ingestion", shape="cylinder", folder="Source")
        legacy_sys = Node("Legacy Systems", shape="cylinder", folder="External")

    # --- Security & Authentication Layer ---
    with Cluster("Security & Auth Layer (Dual Verification)") as security_layer:
        user_auth = Node("Alias & PIN Verification", shape="database")
        session_auth = Node("Session PIN (6-Digit)", shape="database")
        auth_db = Database("app_authcodes (SQL)", folder="Security DB")

    # --- Core Application Logic (Node.js) ---
    with Cluster("Application Logic (Node.js Engine)") as app_logic:
        bot_engine = Node("bot.js (Core Logic)", shape="component")
        display_renderer = Node("botdisplay.js (UI Renderer)", shape="component")
        server_orchestrator = Node("index.js (Orchestrator)", shape="component")
        
        # Internal Logic Sub-components
        with Cluster("Data Entry Modes"):
            waterfall = Node("Waterfall Dialog", shape="process")
            batch_parser = Node("Batch/Email Parser", shape="process")
            regex_engine = Node("Regex & Template Extraction", shape="process")
            
            with Cluster("Processing Techniques"):
                bit_shift = Node("Bit-Shifting (Flags)", shape="process")
                normalize = Node("Data Normalization (Lowercase)", shape="process")

    # --- Search & Retrieval Layer ---
    with Cluster("Search & Retrieval"):
        fuse_search = Node("Fuse.js (Fuzzy Search)", shape="component")
        historical_view = Node("Historical View (Carousel)", shape="component")

    # --- Databases ---
    with Cluster("Data Persistence"):
        main_db = Database("feedbackDb (SQL Server)", folder="Main DB")
        stored_proc = Node("usp_insert_conversation...", shape="process", folder="Logic")

    # --- UI Adaptation Layer ---
    with Cluster("UI Adaptation Layer"):
        adaptive_card = Node("Adaptive Cards", shape="component")
        markdown_card = Node("Markdown / Editable Cards", shape="component")

    # --- Deployment & Infrastructure ---
    with Cluster("Deployment Infrastructure"):
        azure_func = Lambda("Azure Function App", folder="Cloud")
        restify_server = Flask("Restify Server", folder="Local Dev")
        firewall = Firewall("Azure Firewall", shape="firewall")

    # --- Connections ---

    # User & Channel Interaction
    user >> teams
    user >> email
    user >> user_auth
    teams >> bot_engine
    email >> batch_parser
    legacy_sys >> batch_parser

    # Security Flow
    user_auth >> session_auth
    session_auth >> auth_db
    session_auth >> bot_engine
    firewall >> teams
    firewall >> email

    # Core Logic Orchestration
    server_orchestrator >> bot_engine
    bot_engine >> display_renderer

    # Data Entry & Processing Flow
    batch_parser >> regex_engine
    waterfall >> bot_engine
    regex_engine >> normalize
    normalize >> bot_engine
    bot_engine >> bit_shift

    # Search & Retrieval Flow
    bot_engine >> fuse_search
    fuse_search >> historical_view
    historical_view >> display_renderer

    # Data Persistence Flow (Procedural)
    bot_engine >> stored_proc
    stored_proc >> main_db

    # UI Rendering Flow
    display_renderer >> adaptive_card
    display_renderer >> markdown_card
    adaptive_card >> teams
    markdown_card >> teams

    # Deployment Logic
    azure_func >> bot_engine
    restify_server >> bot_engine
    azure_func >> firewall

# Apply styling
security_layer.style(fillcolor="#ffcccc", stroke_color="#cc0000")
app_logic.style(fillcolor="#ccffcc", stroke_color="#00cc00")
Cluster("Data Persistence").style(fillcolor="#ccccff", stroke_color="#0000cc")
Cluster("UI Adaptation Layer").style(fillcolor="#ffffcc", stroke_color="#cc9900")
stored_proc.style(fillcolor="#ffffff", stroke_color="#333333")