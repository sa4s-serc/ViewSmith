import diagrams.programming.framework import Flask, Django
import diagrams.programming.flowchart import StartEnd, Decision, Display
import diagrams.onprem.container import Container
import diagrams.onprem.network import Nginx
import diagrams.elastic.elasticsearch import Elasticsearch
import diagrams.programming.language import Python

diagram = diagrams.Flowchart("EBU PlugIt Architecture: Proxy-Scheduler Pattern", show=True)

# Define Components
# 1. Core Framework (Flask-based microservices)
service = Container("simple_service", label="Microservice (Flask)\n(Action Registry, Business Logic)")
api_layer = Python("api_client", label="PlugItAPI Client")

# 2. Proxy (Django-based front-end/orchestrator)
proxy = Container("standalone_proxy", label="Proxy (Django)\n(Auth, UI, Aggregation)")
templates = Container("static_assets", label="Bootstrap 3.3.5, Jinja2\n(Templates, CSS, JS)")
session_mgr = Container("session_store", label="Custom Session Handler\n(X-Plugitsession-)", color="lightblue")

# 3. Data Layer
database = Container("db_cluster", label="Shared DB\n(Alembic Migrations)", color="lightgreen")
cache = Container("redis_cache", label="Caching Layer\n(Expire Headers)", color="yellow")

# 4. External/Security
web_server = Nginx("ingress", label="Nginx Ingress\n(CORS, Filtering)", color="lightgray")
ip_filter = Display("ip_validator", label="@address_in_networks\n(IP Filtering)", shape="rectangle", style="filled", fillcolor="orange")

# 5. Entry Points
client = StartEnd("client", label="Client Browser/App")

# Relationships & Connections

# Client -> Proxy (Unified Entry)
diagram.from_(client).to_(proxy).label("HTTP Request", style="dashed", offset="E")

# Proxy -> Templates (Render)
diagram.from_(proxy).to_(templates).label("Inject Data", direction="DOWN")

# Proxy -> Session Management
diagram.from_(proxy).to_(session_mgr).label="Set Session Key"

# Proxy -> API Layer (Fetch Data)
diagram.from_(proxy).to_(api_layer).label("GET /plugIt/", dir="DOWN")

# API Layer -> Service (Business Logic)
diagram.from_(api_layer).to_(service).label="Forward Request"

# Service -> Database
diagram.from_(service).to_(database).label="SQL Query", dir="DOWN"

# Service -> Cache
diagram.from_(service).to_(cache).label="Check Cache\n(Expire Header)"

# Cache -> Proxy (Response)
diagram.from_(cache).to_(api_layer).label="Retrieve Data"

# Proxy -> Client (Response with UI)
diagram.from_(proxy).to_(client).label("Render HTML", style="dotted")

# Security: IP Filtering (Pre-Proxy or Ingress)
diagram.from_(web_server).to_(proxy).label="Auth Check\n& IP Filter", dir="DOWN"

# Security: IP Filter Node
diagram.from_(ip_filter).to_(web_server).label("Validate IP", dir="DOWN")

# Add Decision Point for Routing
diagram.from_(client).to_(proxy).label("Route Selection")
diagram.from_(proxy).to_(proxy).note("Unified UI Layer")

# Add Legend/Annotations if needed
diagram.add_note("Architecture: Proxy-Scheduler Pattern", location="center")

diagram.show()