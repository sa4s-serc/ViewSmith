from diagrams import Box, Node
from diagrams.onprem.iac import Ansible
from diagrams.onprem.queue import Redis
from diagrams.onprem.network import Nginx, Firewall
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.framework import Django
from diagrams.programming.language import Python, Bash
from diagrams.elastic.elasticsearch import Elasticsearch

# Define nodes
console_app = Node("Console (Django/DRF)", style="double", fillColor="#E3F2FD", borderColor="#1565C0", direction="TB", align="center", label="Management Plane")
console_server = Node("Nginx/uWSGI", style="box", fillColor="#FFFFFF", borderColor="#1565C0", direction="TB", align="center")
console_db = Node("PostgreSQL", style="box", fillColor="#E8F5E9", borderColor="#2E7D32", direction="TB", align="center")
console_cache = Node("Redis + RQ", style="box", fillColor="#FFF3E0", borderColor="#EF6C00", direction="TB", align="center")
console_api = Node("API Client", style="box", fillColor="#E0F7FA", borderColor="#006064", direction="TB", align="center")
state_machine = Node("Scan State Machine", style="round", fillColor="#FFF9C4", borderColor="#FBC02D", direction="TB", align="center", label="ScheduledScan\n-> Pending\n-> Started")

engine_pool = Node("Engine Pool", style="double", fillColor="#E1BEE7", borderColor="#6A1B9A", direction="TB", align="center", label="Execution Plane")
engine_worker = Node("Dumb Worker Node", style="double", fillColor="#FFFFFF", borderColor="#6A1B9A", direction="TB", align="center")
engine_ssh = Node("SSH Tunnel (autossh)", style="box", fillColor="#ECEFF1", borderColor="#546E7A", direction="TB", align="center", label="encrypted tunnel")
engine_nmap = Node("Nmap/Masscan", style="box", fillColor="#FFEBEE", borderColor="#C62828", direction="TB", align="center", label="Scanning Binaries")
engine_results = Node("Raw Results", style="box", fillColor="#FFFDE7", borderColor="#F9A825", direction="TB", align="center")

deployment = Node("Deployment (Ansible)", style="box", fillColor="#F5F5F5", borderColor="#616161", direction="TB", align="center")
storage = Node("NFS Storage", style="box", fillColor="#E0F2F1", borderColor="#00796B", direction="TB", align="center")
security = Node("Security (Firewall/NAT)", style="box", fillColor="#FBE9E7", borderColor="#BF360C", direction="TB", align="center")

# Create the diagram
diag = Box("Racker Labs Scantron Architecture: Control vs Execution", width=140, height=140)

# Add nodes
diag += Node(console_app)
diag += Node(console_server)
diag += Node(console_db)
diag += Node(console_cache)
diag += Node(console_api)
diag += Node(state_machine)

diag += Node(engine_pool)
diag += Node(engine_worker)
diag += Node(engine_ssh)
diag += Node(engine_nmap)
diag += Node(engine_results)

diag += Node(deployment)
diag += Node(storage)
diag += Node(security)

# Add edges: Management Plane
diag += Edge(console_app, console_server, style="solid", direction="right", label="UI Interaction")
diag += Edge(console_server, console_db, style="solid", direction="right", label="SQL")
diag += Edge(console_db, console_server, style="solid", direction="left", label="SQL")
diag += Edge(console_server, console_cache, style="solid", direction="right", label="Cache/Queue")
diag += Edge(console_cache, console_server, style="solid", direction="left", label="Cache/Queue")
diag += Edge(console_server, console_api, style="solid", direction="right", label="REST API")
diag += Edge(console_api, console_server, style="solid", direction="left", label="REST API")
diag += Edge(console_server, state_machine, style="solid", direction="right", label="Orchestration")
diag += Edge(state_machine, console_server, style="dashed", direction="left", label="Status Updates")

# Add edges: Infrastructure & Security
diag += Edge(deployment, console_server, style="solid", direction="right", label="Provisioning")
diag += Edge(deployment, engine_worker, style="solid", direction="right", label="Provisioning")
diag += Edge(security, console_server, style="solid", direction="right", label="Firewall/SSL")
diag += Edge(security, engine_ssh, style="solid", direction="right", label="SSH Policy")

# Add edges: Control to Execution (SSH Tunnel)
diag += Edge(console_server, engine_ssh, style="dashed", direction="right", label="Job Dispatch")
diag += Edge(engine_ssh, engine_worker, style="solid", direction="right", label="Tunnel Traffic")
diag += Edge(engine_worker, engine_ssh, style="solid", direction="left", label="Scan Results via SSH")

# Add edges: Execution Plane
diag += Edge(engine_worker, engine_nmap, style="solid", direction="right", label="Execute Scans")
diag += Edge(engine_nmap, engine_results, style="solid", direction="right", label="Raw XML/JSON")
diag += Edge(engine_worker, console_cache, style="dashed", direction="right", label="Upload Results")
diag += Edge(engine_results, storage, style="solid", direction="right", label="Store Results")

# Add edges: Data Processing
diag += Edge(console_db, storage, style="dashed", direction="right", label="Sync Data")

# Add edges: Monitoring
diag += Edge(console_server, console_cache, style="dotted", direction="right", label="Metrics")

# Draw diagram
diag.draw("svg", name="scantron_architecture_view")