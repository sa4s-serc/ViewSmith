from diagrams import Container, Domain, Cluster, Application, Edge, System
from diagrams.onprem import server, database, web, monitoring, network
from diagrams.programming import framework, language
from diagrams.aws import general

# Define the Architectural View for EBU PlugIt
# Represents the "Service-Proxy" Dual-Layer Architecture
# Highlights decoupling of Application Logic (Services) from Hosting Platform (Proxy)

# --- Domain/Context ---
enterprise = Container("Enterprise Boundary (EBU.io)")

# --- Layer 1: Service Layer (plugit) ---
# Isolated, Flask-based applications providing specific features
services_container = Container("Service Layer (plugit)", "Flask-based Microservices")

# Representative service example (e.g., Polling or Voting)
# Using a generic web server representation for the Flask app
polling_service = server("Polling Service", "Flask")

# Another example service
voting_service = server("Voting Service", "Flask")

# Internal communication within the service layer
service_mesh = network("Internal Service Mesh", "HTTP/REST")

# --- Layer 2: Proxy Layer (plugit_proxy) ---
# Django-based host platform acting as a strict gateway
proxy_layer = Container("Proxy Layer (plugit_proxy)", "Django-based Gateway")

# The main orchestration view
proxy_app = web("Proxy App", "Django", "Orchestrates Context & Security")

# The client bridge that wraps requests to remote services
service_bridge = web("Service Bridge", "plugIt.py", "Client SDK Wrapper")

# --- Layer 3: Frontend Presentation ---
# Unified UI Layer using Bootstrap and Backbone
frontend_layer = Container("Frontend Presentation", "Bootstrap 3.3.5 / Backbone.js")

# The client-side router and view logic
client_router = web("Backbone Router", "Client-Side MVC")
# The unified UI template
ui_template = web("Base Template", "Jinja2 + Bootstrap")

# --- Layer 4: Data & Infrastructure ---
# Database management using Alembic/SQLAlchemy
db_layer = Container("Data & Infrastructure")

# The central database for user sessions, roles, and org data
central_db = database("PostgreSQL", "User Auth & RBAC")
# Local caches for service metadata and responses
service_cache = database("Redis", "Action Caches & Metadata")

# --- External Dependencies ---
# Email handling (POP3/IMAP bridge)
email_system = Container("External Systems")
mail_server = server("POP3/IMAP Server", "Encrypted Mail Bridge")

# Internet/External Clients
internet = Container("Internet")
user_client = web("User Browser", "Chrome/Firefox")
external_app = web("External App", "Embedding Client")

# --- Connections & Relationships ---

# 1. Client Interaction
# Users and external apps access the Proxy
user_client >> web("HTTPS Request", "HTTP/1.1")
external_app >> web("CORS Request", "Cross-Origin")

# 2. The Proxy as a Gateway
# The Proxy handles authentication and routes requests
proxy_app >> database("Authenticate User", "SQL Query")
proxy_app >> service_bridge

# 3. Service Invocation (Standard Mode)
# Proxy calls the Service, which returns HTML
service_bridge >> polling_service
service_bridge >> voting_service
polling_service >> proxy_app
voting_service >> proxy_app
proxy_app >> ui_template

# 4. Template Inclusion (PlugItInclude)
# Services can include partials from other actions without executing logic
polling_service -.-> ui_template
voting_service -.-> ui_template

# 5. Internal Service Mesh
polling_service <--> service_mesh
voting_service <--> service_mesh

# 6. Caching
service_bridge << database("Cache Hit", "Get Metadata")
service_bridge >> database("Cache Store", "Save Response")
service_cache >- web("Inject OrgaMode", "Context Injection")

# 7. Database Interactions
central_db >- web("Read User Context", "RBAC Check")
proxy_app >- database("Log Access", "Audit Trail")

# 8. Email Handling (Async/Event-driven)
mail_server >> server("Check Mail Command", "check_mail.py")
server("Check Mail Command") >> proxy_app

# 9. Security & Network Controls
network("Firewall", "Network ACLs") << internet
network("Firewall") >> proxy_app
proxy_app >> network("CSRF Token", "Session Integrity")
proxy_app >> network("SSL Termination", "TLS 1.2")

# 10. Styling & Assets (Static)
web("Static Assets", "CSS/JS Files") >> frontend_layer
web("Static Assets") << database("Serving", "CDN or Local FS")

# Layout Instructions (Visual Grouping)
with Container("Core Framework Components"):
    services_container
    proxy_layer
    frontend_layer
    db_layer

with Container("External Environment"):
    internet
    email_system

# Finalizing the graph style
graph_attr = {
    'rankdir': 'TB',
    'ranksep': '1.2',
    'nodesep': '1.0',
    'fontname': 'Helvetica',
    'ratio': 'compress'
}

# Define specific node attributes for clarity
node_attr = {
    'shape': 'box',
    'style': 'filled,filledcolor=lightblue',
    'fontname': 'Helvetica',
    'fontcolor': 'black'
}

# Apply attributes to specific nodes if needed
# (Graphviz handles the rest based on the structure built above)