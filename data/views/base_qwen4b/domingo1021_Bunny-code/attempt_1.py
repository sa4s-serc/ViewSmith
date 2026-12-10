from diagrams import CLL, Cloud
from diagrams.aws.general import Client
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.database import MySQL
from diagrams.onprem.database import InfluxDB
from diagrams.onprem.inmemory import Redis
from diagrams.k8s.clusterconfig import HPA
from diagrams.onprem.vcs import Github
from diagrams.onprem.container import Docker
from diagrams.aws.migration import ApplicationIntegration
from diagrams.onprem.iac import Ansible

# Create the diagram
arch_view = CLL("Bunny-Code Backend Architecture", scale=1.5)

# Define Components
# Clients
user_client = Client("Bunny-Code Client")
battle_client = Client("Competitive Battle Client")
collab_client = Client("Collaborative Editor Client")

# External Services
github_repo = Github("Code Repository")
docker_registry = Docker("Docker Registry")
aws_s3 = ApplicationIntegration("AWS S3 (Media/Files)")

# Internal Services
api_server = Cloud("API Server (Node.js/Express)")
socket_server = Cloud("Socket.IO Server")
sandbox_worker = Cloud("Sandbox Worker (Docker)")
scheduler = Cloud("Scheduler")

# Databases
mysql_db = MySQL("MySQL (Metadata)")
redis_cache = Redis("Redis (Cache/State)")
influx_db = InfluxDB("InfluxDB (Time-Series)")

# Connectors & Relationships
# Client to API/Socket
arch_view += user_client -> api_server : "REST / API"
arch_view += battle_client -> socket_server : "Socket.IO"
arch_view += collab_client -> socket_server : "Socket.IO"

# API Server Logic
arch_view += api_server -> scheduler : "Tasks"
arch_view += api_server -> mysql_db : "CRUD"
arch_view += api_server -> redis_cache : "Cache"

# Socket Server Logic
arch_view += socket_server -> mysql_db : "Session/State"
arch_view += socket_server -> redis_cache : "Battle State"

# Execution Environment
arch_view += api_server -> sandbox_worker : "SSH/SCP"
arch_view += scheduler -> sandbox_worker : "Job Queue"
arch_view += sandbox_worker -> aws_s3 : "Upload Results"
arch_view += sandbox_worker -> mysql_db : "Post Results"

# Data Flow
arch_view += github_repo -> api_server : "Source Code"
arch_view += docker_registry -> api_server : "Images"
arch_view += mysql_db -> redis_cache : "Cache Hit"
arch_view += redis_cache -> socket_server : "Broadcast"