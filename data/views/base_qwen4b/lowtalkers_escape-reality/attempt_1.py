from diagrams import Cloud, CloudComputer, Box, BoxComputer, Connector, Flow, FlowComputer, FlowEdge, BoxEdge, Node, Edge
from diagrams.aws.general import Client, Server, Database, Storage, CDN, Firewall, Internet
from diagrams.gcp.ml import AutoML
from diagrams.onprem.queue import RabbitMQ, Kafka
from diagrams.onprem.database import MariaDB, PostgreSQL
from diagrams.onprem.database import MySQL
from diagrams.onprem.network import Nginx
from diagrams.onprem.container import Docker
from diagrams.firebase.develop import Authentication
from diagrams.amazonaws import S3
from diagrams.amazonaws import Lambda
from diagrams.amazonaws import EC2
from diagrams.amazonaws import RDS
from diagrams.amazonaws import CloudFront
from diagrams.amazonaws import Route53
from diagrams.amazonaws import ElastiCache
from diagrams.amazonaws import SNS
from diagrams.amazonaws import SQS
from diagrams.onprem.iac import Terraform

# Define the Architectural View
# This view represents the "Immersive VR Photo-Sharing Platform" architecture.
# It highlights the Hybrid Frontend (React + A-Frame), Monorepo Backend (Node.js), 
# and the data flow involving S3, MariaDB, and specialized processing.

# Create the container for the whole system
system = Box("Immersive VR Photo-Sharing Platform", fill="#2c3e50", color="#ecf0f1", border="#bdc3c7", width=12)

# 1. Client Layer (VR Experience)
client = Node("VR Client (React + A-Frame)", fill="#3498db", color="#ffffff", border="#2980b9", width=6)
client_edge = Edge(system, client, style="dashed", label="Web/VR App")

# 2. Hybrid Frontend Architecture
# React Layer (Lobby, Login, Modals)
react_layer = Box("React Layer", fill="#9b59b6", color="#ffffff", border="#8e44ad", width=5)
react_client = Node("React UI (Lobby, Auth)", fill="#8e44ad", color="#ffffff", border="#71368a", width=4)
react_edge = Edge(system, react_layer, style="dashed", label="State Management")
edge_connect = Edge(react_client, client, label="Rendering")

# A-Frame Layer (3D Rendering, Spatial Entities)
aframe_layer = Box("A-Frame Layer", fill="#e67e22", color="#ffffff", border="#d35400", width=5)
aframe_entity = Node("3D World (A-Frame)", fill="#d35400", color="#ffffff", border="#e67e22", width=4)
edge_aframe = Edge(system, aframe_layer, style="dashed", label="3D Rendering")
edge_aframe_connect = Edge(aframe_entity, client, label="Interaction")

# Bridging Mechanism
bridge = Node("aframe-react Bridge", fill="#f39c12", color="#ffffff", border="#f1c40f", width=3)
edge_bridge = Edge(react_layer, aframe_layer, style="dotted", label="Communication")

# 3. Backend Layer (Node.js Monorepo)
backend = Box("Node.js Backend (Monorepo)", fill="#27ae60", color="#ffffff", border="#2ecc71", width=5)
backend_client = Node("Server (Express/Controller)", fill="#2ecc71", color="#ffffff", border="#27ae60", width=4)
edge_backend = Edge(system, backend, style="dashed", label="RESTful API")

# 4. Database Layer (MariaDB)
db_layer = Box("Database Layer", fill="#2980b9", color="#ffffff", border="#2c3e50", width=5)
db_node = Node("MariaDB (Primary Storage)", fill="#2980b9", color="#ffffff", border="#2c3e50", width=4)
edge_db = Edge(backend_client, db_node, label="Sequelize ORM")

# 5. Storage & Caching Layer (S3 & Redis)
storage_layer = Box("Storage & Cache Layer", fill="#16a085", color="#ffffff", border="#1abc9c", width=5)

# AWS S3 for Photos
s3_node = Node("AWS S3 (vrpics)", fill="#1abc9c", color="#ffffff", border="#16a085", width=3)
edge_s3_upload = Edge(backend_client, s3_node, label="Image Upload")
edge_s3_render = Edge(s3_node, aframe_entity, label="Asset Fetch")

# Redis for Caching (Wikipedia/Planning)
redis_node = Node("Redis (Caching)", fill="#fff3e0", border="#e67e22", width=3)
edge_redis = Edge(backend_client, redis_node, label="Cache")

# 6. Image Processing (Sharp, Guetzli)
process_layer = Box("Image Processing Pipeline", fill="#8e44ad", color="#ffffff", border="#71368a", width=4)
sharp_node = Node("Sharp + Guetzli", fill="#8e44ad", color="#ffffff", border="#71368a", width=3)
edge_sharp = Edge(s3_node, sharp_node, label="Resize/Compress")
edge_sharp_out = Edge(sharp_node, s3_node, label="Optimized Asset")

# 7. Security & DevOps
security = Node("AWS WAF / IAM", fill="#2c3e50", color="#ffffff", border="#ecf0f1", width=2)
edge_security = Edge(system, security, style="dashed", label="Security")
devops = Node("Terraform (IaC)", fill="#f1c40f", color="#2c3e50", border="#f39c12", width=2)
edge_devops = Edge(system, devops, style="dashed", label="Infrastructure")

# Connect components within the system
edge_seg = Edge(system, security, style="dashed", label="Security")
edge_seg2 = Edge(system, devops, style="dashed", label="IaC")

# Add Labels and Style
edge_seg.label = "Security"
edge_seg2.label = "Infrastructure"
edge_backend.label = "REST API"
edge_db.label = "ORM"
edge_s3_upload.label = "Upload"
edge_s3_render.label = "Asset Fetch"
edge_sharp.label = "Process"
edge_sharp_out.label = "Optimized"
edge_redis.label = "Cache"
edge_bridge.label = "Bridge"

# Draw the diagram
Cloud(system, client, react_layer, aframe_layer, backend, db_layer, storage_layer, process_layer, security, devops, edge_seg, edge_seg2, edge_backend, edge_db, edge_s3_upload, edge_s3_render, edge_sharp, edge_sharp_out, edge_redis, edge_bridge)