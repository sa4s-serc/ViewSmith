import diagrams.programming.framework import Flask, Django
import diagrams.programming.flowchart import StartEnd, Decision, Display
import diagrams.onprem.network import Nginx
import diagrams.onprem.container import Container
import diagrams.onprem.database import MySQL, PostgreSQL
import diagrams.elastic.elasticsearch import Elasticsearch
import diagrams.onprem.queue import RabbitMQ
import diagrams.onprem.storage import S3

diagram = diagrams.Flowchart("EBU PlugIt Architecture: Proxy-Scheduler Pattern", show=True)

# Define Components
# 1. Client Side
client = StartEnd("Client", label="User Browser/App", shape="start")
ui = Container("frontend_ui", label="Bootstrap 3.3.5\n(Jinja2 Templates, CSS, JS)", color="#e1f5fe")
session_mgr = Container("session_mgr", label="Session Store\n(X-Plugitsession-)", style="filled", fillcolor="#c8e6c9")

# 2. Proxy Layer (Django-based)
proxy = Container("standalone_proxy", label="Proxy (Django)\n(Auth, UI, Aggregation, Caching)", style="filled", fillcolor="#bbdefb")
proxy_db = Container("proxy_db", label="Proxy Data\n(User Context, Config)", color="#ffecb3")

# 3. Core Framework & Microservices (Flask-based)
service_registry = Container("service_registry", label="Action Registry\n(Action Metadata, Routes)", style="dotted", fillcolor="#f3e5f5")
microservice = Container("simple_service", label="Microservice (Flask)\n(Business Logic, DB, API)", style="dotted", fillcolor="#f3e5f5")
service_db = Container("service_db", label="Service Data\n(Shared DB, Alembic)", color="#c8e6c9")
service_cache = Container("service_cache", label="Service Cache\n(Expire Headers)", style="dotted", fillcolor="#fff9c4")
api_client = Python("api_client", label="PlugItAPI Client")

# 4. Infrastructure & External
ingress = Nginx("ingress", label="Nginx Ingress\n(CORS, IP Filtering)", color="#bdbdbd")
external_queue = RabbitMQ("external_queue", label="Message Queue\n(Async Tasks)", color="#ffccbc")
external_storage = S3("external_storage", label="Object Storage\n(File Uploads)", color="#f5f5f5")

# Relationships & Connections

# Client -> UI -> Proxy
diagram.from_(client).to_(ui).label("Request", style="dashed")
diagram.from_(ui).to_(proxy).label("Render Template", direction="DOWN")

# Proxy -> Session Management
diagram.from_(proxy).to_(session_mgr).label="Set Session Key"

# Proxy -> API Client (Fetch Data from Services)
diagram.from_(proxy).to_(api_client).label="Forward Request\n(GET /plugIt/)", direction="DOWN", style="dashed")

# API Client -> Service Registry
diagram.from_(api_client).to_(service_registry).label="Lookup Actions", direction="DOWN"

# Service Registry -> Microservice
diagram.from_(service_registry).to_(microservice).label="Invoke Logic", direction="DOWN", style="dotted"

# Microservice -> Service DB
diagram.from_(microservice).to_(service_db).label="Query Data", direction="DOWN", style="dotted"

# Microservice -> Service Cache
diagram.from_(microservice).to_(service_cache).label="Cache Result", direction="DOWN", style="dotted"

# Proxy -> UI (Inject Data)
diagram.from_(proxy).to_(ui).label("Inject Dynamic Data", direction="DOWN")

# Proxy -> Client (Response)
diagram.from_(proxy).to_(client).label("Render HTML", style="dotted", offset="E")

# Infrastructure: Ingress -> Proxy
diagram.from_(ingress).to_(proxy).label="Auth Check\n& IP Filter", direction="DOWN", style="solid"

# Infrastructure: Queue Integration (Async)
diagram.from_(proxy).to_(external_queue).label="Publish Task\n(check_mail)", direction="DOWN", style="dashed"

# Infrastructure: Storage Integration
diagram.from_(microservice).to_(external_storage).label="Upload/Download", direction="DOWN", style="dashed"

# Add Legend/Annotations
diagram.add_note("Architecture: Proxy-Scheduler Pattern\nProxy handles Auth/UI, Services handle Logic.", location="center")
diagram.add_note("Decoupled Data/Process Isolation\nServices can be shadow deployed independently.", location="bottom")

diagram.show()