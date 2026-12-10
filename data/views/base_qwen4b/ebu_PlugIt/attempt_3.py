import diagrams.programming.framework import Flask, Django
from diagrams.programming.flowchart import StartEnd, Display, Decision
from diagrams.onprem.network import Nginx, Apache
from diagrams.onprem.container import Container
from diagrams.onprem.database import MySQL, PostgreSQL
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.storage import S3
from diagrams.programming.flowchart import Joiner, Splitter

diagram = diagrams.Flowchart("EBU PlugIt: Proxy-Scheduler Pattern", show=False)

# Client Side
client = StartEnd("Client", label="User Browser/App", shape="start")
ui = Container("ui_layer", label="Unified UI\n(Bootstrap 3.3.5\nJinja2 Templates)", color="#e1f5fe", fillcolor="#e1f5fe", style="filled")
session_mgr = Container("session_mgr", label="Session Management\n(X-Plugitsession-)", style="dotted", fillcolor="#c8e6c9")

# Proxy Layer (Django-based)
proxy = Container("proxy_django", label="Proxy (Django)\n(Auth, Aggregation, Rendering)", color="#bbdefb", fillcolor="#bbdefb", style="filled")
proxy_db = Container("proxy_db", label="Proxy Data\n(User Context, Caching)", color="#ffecb3", fillcolor="#ffecb3", style="filled")

# Core Framework (Flask-based)
action_registry = Container("action_registry", label="Action Registry\n(Action Metadata, Routes)", style="dotted", fillcolor="#f3e5f5")
api_gateway = Container("api_gateway", label="PlugIt API Gateway\n(PluggitAPI Client)", color="#c8e6c9", fillcolor="#c8e6c9", style="filled")
microservice = Container("microservice_flask", label="Microservice (Flask)\n(Business Logic, DB)", color="#ce93d8", fillcolor="#ce93d8", style="filled")
service_db = Container("service_db", label="Service Data\n(Shared DB, Alembic)", color="#c8e6c9", fillcolor="#c8e6c9", style="filled")
service_cache = Container("service_cache", label="Service Cache\n(Expire Headers)", style="dotted", fillcolor="#fff9c4")

# Infrastructure
ingress = Nginx("ingress", label="Nginx Ingress\n(CORS, IP Filtering)", color="#bdbdbd", fillcolor="#bdbdbd", style="filled")
mq = RabbitMQ("mq", label="Message Queue\n(Async Tasks)", color="#ffccbc", fillcolor="#ffccbc", style="filled")
storage = S3("storage", label="Object Storage\n(File Uploads)", color="#f5f5f5", fillcolor="#f5f5f5", style="filled")

# Connections

# Client interactions
diagram.from_(client).to_(ui).label("Request", style="dashed")
diagram.from_(ui).to_(proxy).label("Render Template", direction="DOWN")
diagram.from_(proxy).to_(client).label("Render HTML\nDynamic Data", style="dotted", offset="E")

# Proxy Interactions
diagram.from_(proxy).to_(session_mgr).label="Set Session Key"
diagram.from_(proxy).to_(proxy_db).label="Fetch/Cached Data", style="dashed"
diagram.from_(proxy).to_(action_registry).label="Lookup Actions", style="dotted"

# Proxy to Service Communication
diagram.from_(proxy).to_(api_gateway).label="Forward Request\n(POST/GET /plugIt/)", direction="DOWN", style="solid"
diagram.from_(api_gateway).to_(microservice).label="Invoke Logic", direction="DOWN"
diagram.from_(microservice).to_(api_gateway).label="Return Result", direction="UP", style="solid"

# Service Internal
diagram.from_(microservice).to_(service_db).label="Query Data", direction="DOWN", style="dotted"
diagram.from_(microservice).to_(service_cache).label="Cache Response", direction="DOWN", style="dotted"

# Infrastructure Connections
diagram.from_(ingress).to_(proxy).label="Auth Check\n& IP Filter", direction="DOWN", style="solid"
diagram.from_(microservice).to_(storage).label="File Upload/Download", direction="DOWN", style="dashed"

# Async Tasks (Check Mail)
diagram.from_(proxy).to_(mq).label="Publish Task\n(Async Mail Check)", direction="DOWN", style="dashed"

# Legend/Notes
diagram.add_note("Proxy-Scheduler Pattern\nProxy: Auth/UI/Aggregation", location="center", style="filled", fillcolor="#fff9c4")
diagram.add_note("Services: Isolated Business Logic", location="right", style="filled", fillcolor="#fff9c4")
diagram.add_note("Core Library: Action Registry/Decorators", location="bottom", style="filled", fillcolor="#fff9c4")

diagram.show()