from diagrams import Container, Diagram, Node
from diagrams.aws.compute import ContainerService
from diagrams.aws.database import SqlServer
from diagrams.onprem.database import Database
from diagrams.onprem.security import Firewall
from diagrams.programming.language import NodeJS
from diagrams.programming.framework import Flask
from diagrams.generic.net import RestAPI
from diagrams import Graph
from diagrams import Box

# Define the diagram
with Diagram("MAAV-1 Enterprise Conversation Bot Architecture", show=False):
    
    # --- External Actors ---
    user = Node("Enterprise Employee", shape="box", folder="User")
    teams = Node("Microsoft Teams / Chat", shape="box", folder="Channel")
    email = Node("Email Ingestion", shape="box", folder="Source")
    
    # --- Security & Access Layer ---
    security_layer = Container("Security & Auth Layer", folder="Security")
    user_auth = Node("Alias & PIN Verification", shape="box", folder="Auth")
    session_auth = Node("Session PIN (6-digit)", shape="box", folder="Auth")
    auth_db = Node("app_authcodes (SQL)", shape="cylinder", folder="Database")
    
    # --- Core Application Logic (Node.js) ---
    app_logic = Container("Application Logic", folder="Node.js Backend")
    bot_engine = Node("bot.js (Core Engine)", shape="box", folder="Logic")
    display_renderer = Node("botdisplay.js (UI Renderer)", shape="box", folder="Logic")
    server_orchestrator = Node("index.js (Orchestrator)", shape="box", folder="Logic")
    
    # --- Data Entry & Processing Modules ---
    processing = Container("Data Processing & Entry", folder="Processing")
    waterfall_dialog = Node("Waterfall Dialog", shape="box", folder="Dialog")
    batch_parser = Node("Batch/Email Parser", shape="box", folder="Parsing")
    regex_extractor = Node("Regex & Template Extraction", shape="box", folder="Parsing")
    
    # --- Search & Retrieval ---
    search_layer = Container("Search & Retrieval", folder="Search")
    fuse_search = Node("Fuse.js (Fuzzy Search)", shape="box", folder="Search")
    historical_view = Node("Historical View (Carousel)", shape="box", folder="View")
    
    # --- Databases ---
    main_db = Node("feedbackDb (SQL Server)", shape="cylinder", folder="Database")
    main_db_proc = Node("usp_insert_conversation", shape="box", folder="Stored Proc")
    
    # --- UI Adaptation ---
    ui_display = Container("UI Adaptation Layer", folder="Presentation")
    adaptive_card = Node("Adaptive Cards", shape="box", folder="UI")
    markdown_card = Node("Markdown / Editable Cards", shape="box", folder="UI")
    
    # --- Flow Connections ---
    
    # User Interaction
    user >> teams
    user >> email
    
    # Channel to Bot
    teams >> bot_engine
    email >> batch_parser
    
    # Security Flow
    user >> user_auth
    user_auth >> session_auth
    session_auth >> auth_db
    session_auth >> bot_engine
    
    # Core Logic Flow
    bot_engine >> display_renderer
    server_orchestrator >> bot_engine
    
    # Processing Flow
    batch_parser >> regex_extractor
    waterfall_dialog >> bot_engine
    regex_extractor >> bot_engine
    bot_engine >> display_renderer
    
    # Data Persistence
    bot_engine >> main_db_proc
    main_db_proc >> main_db
    
    # Search Flow
    bot_engine >> fuse_search
    fuse_search >> historical_view
    historical_view >> ui_display
    
    # UI Presentation
    display_renderer >> adaptive_card
    display_renderer >> markdown_card
    adaptive_card >> teams
    markdown_card >> teams

# Apply styling for clarity
security_layer.style(fillcolor="#ff9999", stroke_color="#cc0000")
app_logic.style(fillcolor="#99ccff", stroke_color="#0000cc")
processing.style(fillcolor="#ffff99", stroke_color="#cccc00")
database_style = {"fillcolor": "#e6f3ff", "stroke_color": "#0000ff"}
main_db.style(database_style)
auth_db.style(database_style)

# Highlight key architectural patterns
bot_engine.style(shape="rect", fillcolor="#ffffff", stroke_color="#333333")