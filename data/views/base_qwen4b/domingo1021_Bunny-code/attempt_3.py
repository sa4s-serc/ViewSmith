from diagrams import Cloud, Server, Database, Database, Database, Cube, Process, Firewall
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.database import MySQL
from diagrams.onprem.database import InfluxDB
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.container import Docker
from diagrams.onprem.security import Firewall

# Create the diagram
arch_view = Cloud("Bunny-Code Backend Architecture", scale=1.5)

# Define Clients
user_client = Cloud("Bunny-Code Client")
battle_client = Cloud("Battle Client")
collab_client = Cloud("Collaborative Editor Client")

# Infrastructure & Entry Points
public_firewall = Firewall("Nginx / Load Balancer")
api_server = Server("API Server (Node.js/Express)")
socket_server = Server("Socket.IO Server")

# Execution Environment
sandbox_worker = Docker("Sandbox Worker (Docker Containers)")
scheduler = Process("Scheduler")

# Polyglot Persistence
mysql_db = MySQL("MySQL (Metadata/Relational)")
redis_cache = Redis("Redis (Cache/Session/State)")
influx_db = InfluxDB("InfluxDB (Time-Series)")

# External Services
aws_s3 = Cube("AWS S3 (Storage)")
github_repo = Cloud("GitHub (Repo)")

# Relationships
# Clients connect to entry points
arch_view += user_client -> public_firewall : "REST / API"
arch_view += battle_client -> public_firewall : "REST / API"
arch_view += collab_client -> public_firewall : "Socket.IO"

# Public Firewall to Servers
arch_view += public_firewall -> api_server : "HTTPS"
arch_view += public_firewall -> socket_server : "WSS"

# API Server to Internal Services
arch_view += api_server -> mysql_db : "CRUD / SQL"
arch_view += api_server -> redis_cache : "Cache / Session"
arch_view += api_server -> scheduler : "Job Queue"

# Scheduler to Sandbox
arch_view += scheduler -> sandbox_worker : "SSH / SCP"

# Socket Server to Internal Services
arch_view += socket_server -> redis_cache : "State / Broadcast"
arch_view += socket_server -> mysql_db : "Session / State"

# Sandbox Worker Logic
arch_view += sandbox_worker -> aws_s3 : "Upload / Download"
arch_view += sandbox_worker -> mysql_db : "Post Results"
arch_view += sandbox_worker -> influx_db : "Record Replay Events (Time-Series)"

# External Dependencies
arch_view += github_repo -> public_firewall : "Source Code"
arch_view += docker_registry = Cloud("Docker Registry") : "Images" -> public_firewall