from diagrams import Cloud, Box, Node, Edge, EdgeStyle, Label
from diagrams.onprem.iac import Ansible, Terraform
from diagrams.onprem.queue import Redis, RabbitMQ
from diagrams.onprem.network import Nginx, Firewall, NAT
from diagrams.programming.language import Python, Javascript, Bash
from diagrams.oci.security import CloudGuard, CloudGuardWhite
from diagrams.elastic.elasticsearch import Elasticsearch, Kibana
from diagrams.programming.framework import Django
from diagrams.onprem.container import Docker
from diagrams.aws.network import NATGateway
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.workflow import Ansible

# Define nodes
console_app = Node("Console App (Django/DRF)", style="double", fillColor="#E3F2FD", borderColor="#1565C0", direction="TB", align="center", label="Control Plane")
console_server = Node("Console Server (Nginx/uWSGI)", style="box", fillColor="#FFFFFF", borderColor="#1565C0", direction="TB", align="center")
console_db = Node("PostgreSQL", style="box", fillColor="#E8F5E9", borderColor="#2E7D32", direction="TB", align="center")
console_cache = Node("Redis + RQ", style="box", fillColor="#FFF3E0", borderColor="#EF6C00", direction="TB", align="center")
console_api = Node("API Client", style="box", fillColor="#E0F7FA", borderColor="#006064", direction="TB", align="center")

engine_pool = Node("Engine Pool", style="double", fillColor="#E1BEE7", borderColor="#6A1B9A", direction="TB", align="center", label="Execution Plane")
engine_worker = Node("Engine Worker (Dumb)", style="double", fillColor="#FFFFFF", borderColor="#6A1B9A", direction="TB", align="center")
engine_ssh = Node("Engine (via SSH Tunnel)", style="box", fillColor="#ECEFF1", borderColor="#546E7A", direction="TB", align="center", label="autossh")
engine_db = Node("PostgreSQL", style="box", fillColor="#E8F5E9", borderColor="#2E7D32", direction="TB", align="center")
engine_cache = Node("Redis", style="box", fillColor="#FFF3E0", borderColor="#EF6C00", direction="TB", align="center")
engine_nmap = Node("Nmap / Masscan", style="box", fillColor="#FFEBEE", borderColor="#C62828", direction="TB", align="center", label="Scanning Tools")
engine_results = Node("Engine Results", style="box", fillColor="#FFFDE7", borderColor="#F9A825", direction="TB", align="center")

deployment = Node("Deployment (Ansible)", style="box", fillColor="#F5F5F5", borderColor="#616161", direction="TB", align="center")
security = Node("Security (Firewall/NAT/SSH)", style="box", fillColor="#FBE9E7", borderColor="#BF360C", direction="TB", align="center")
storage = Node("Storage (NFS)", style="box", fillColor="#E0F2F1", borderColor="#00796B", direction="TB", align="center")
nginxs = Node("Nginx (Reverse Proxy)", style="box", fillColor="#FFF8E1", borderColor="#FFB300", direction="TB", align="center")
prometheus = Node("Prometheus", style="box", fillColor="#F1F8E9", borderColor="#33691E", direction="TB", align="center")
grafana = Node("Grafana", style="box", fillColor="#FFFDE7", borderColor="#FBC02D", direction="TB", align="center")
state_machine = Node("Scan State Machine", style="round", fillColor="#FFF9C4", borderColor="#FBC02D", direction="TB", align="center", label="ScheduledScan\n-> Pending\n-> Started\n-> Completed")

# Create the diagram
diag = Box("Scantron Architecture: Management Plane vs Execution Plane", width=120, height=120)

# Add nodes
diag += Node(console_app, style="double", fillColor="#E3F2FD", borderColor="#1565C0", direction="TB", align="center")
diag += Node(console_server, style="box", fillColor="#FFFFFF", borderColor="#1565C0", direction="TB", align="center")
diag += Node(console_db, style="box", fillColor="#E8F5E9", borderColor="#2E7D32", direction="TB", align="center")
diag += Node(console_cache, style="box", fillColor="#FFF3E0", borderColor="#EF6C00", direction="TB", align="center")
diag += Node(console_api, style="box", fillColor="#E0F7FA", borderColor="#006064", direction="TB", align="center")

diag += Node(engine_pool, style="double", fillColor="#E1BEE7", borderColor="#6A1B9A", direction="TB", align="center", label="Distributed Engine Pool")
diag += Node(engine_worker, style="double", fillColor="#FFFFFF", borderColor="#6A1B9A", direction="TB", align="center")
diag += Node(engine_ssh, style="box", fillColor="#ECEFF1", borderColor="#546E7A", direction="TB", align="center", label="SSH Tunnel (autossh)")
diag += Node(engine_db, style="box", fillColor="#E8F5E9", borderColor="#2E7D32", direction="TB", align="center")
diag += Node(engine_cache, style="box", fillColor="#FFF3E0", borderColor="#EF6C00", direction="TB", align="center")
diag += Node(engine_nmap, style="box", fillColor="#FFEBEE", borderColor="#C62828", direction="TB", align="center", label="Nmap/Masscan")
diag += Node(engine_results, style="box", fillColor="#FFFDE7", borderColor="#F9A825", direction="TB", align="center")

diag += Node(deployment, style="box", fillColor="#F5F5F5", borderColor="#616161", direction="TB", align="center")
diag += Node(security, style="box", fillColor="#FBE9E7", borderColor="#BF360C", direction="TB", align="center")
diag += Node(storage, style="box", fillColor="#E0F2F1", borderColor="#00796B", direction="TB", align="center")
diag += Node(nginxs, style="box", fillColor="#FFF8E1", borderColor="#FFB300", direction="TB", align="center")
diag += Node(prometheus, style="box", fillColor="#F1F8E9", borderColor="#33691E", direction="TB", align="center")
diag += Node(grafana, style="box", fillColor="#FFFDE7", borderColor="#FBC02D", direction="TB", align="center")
diag += Node(state_machine, style="round", fillColor="#FFF9C4", borderColor="#FBC02D", direction="TB", align="center")

# Add edges
# Console Management Plane
diag += Edge(console_app, console_server, style="solid", direction="right", arrow="classic")
diag += Edge(console_server, console_app, style="solid", direction="left", arrow="classic")
diag += Edge(console_server, console_db, style="solid", direction="right", arrow="classic", label="SQL")
diag += Edge(console_db, console_server, style="solid", direction="left", arrow="classic", label="SQL")
diag += Edge(console_server, console_cache, style="solid", direction="right", arrow="classic", label="Cache/Queue")
diag += Edge(console_cache, console_server, style="solid", direction="left", arrow="classic", label="Cache/Queue")
diag += Edge(console_server, console_queue, style="solid", direction="right", arrow="classic", label="RQ Jobs")
diag += Edge(console_queue, console_server, style="solid", direction="left", arrow="classic", label="RQ Jobs")
diag += Edge(console_api, console_server, style="solid", direction="right", arrow="classic", label="REST API")
diag += Edge(console_server, console_api, style="solid", direction="left", arrow="classic", label="REST API")

# Deployment and Security Infrastructure
diag += Edge(deployment, console_server, style="solid", direction="right", arrow="classic", label="Ansible Provisioning")
diag += Edge(deployment, engine_worker, style="solid", direction="right", arrow="classic", label="Ansible Provisioning")
diag += Edge(deployment, security, style="solid", direction="right", arrow="classic", label="Config")
diag += Edge(security, console_server, style="solid", direction="right", arrow="classic", label="Firewall/SSL")
diag += Edge(security, engine_ssh, style="solid", direction="right", arrow="classic", label="SSH Policy")

# Execution Plane: Console to Engine (SSH)
diag += Edge(console_server, engine_ssh, style="dashed", direction="right", arrow="classic", label="Job Dispatch via SSH")
diag += Edge(engine_ssh, engine_worker, style="solid", direction="right", arrow="classic")
diag += Edge(engine_worker, engine_ssh, style="solid", direction="left", arrow="classic", label="Scan Results via SSH")

# Engine Internal Processing
diag += Edge(engine_worker, engine_nmap, style="solid", direction="right", arrow="classic")
diag += Edge(engine_nmap, engine_results, style="solid", direction="right", arrow="classic")
diag += Edge(engine_worker, engine_cache, style="solid", direction="right", arrow="classic")
diag += Edge(engine_cache, engine_worker, style="solid", direction="left", arrow="classic")

# Data Storage and Processing
diag += Edge(engine_results, storage, style="solid", direction="right", arrow="classic")
diag += Edge(storage, engine_results, style="solid", direction="left", arrow="classic")
diag += Edge(engine_db, console_db, style="dashed", direction="right", arrow="classic", label="Sync Results")

# State Management
diag += Edge(console_server, state_machine, style="solid", direction="right", arrow="classic", label="Orchestration")
diag += Edge(state_machine, console_server, style="dashed", direction="left", arrow="classic", label="Status Updates")

# Monitoring and Visualization
diag += Edge(console_server, prometheus, style="solid", direction="right", arrow="classic")
diag += Edge(prometheus, grafana, style="solid", direction="right", arrow="classic")

# Add labels for clarity
diag += Label("Control Plane", console_app, style="text", fillColor="none", direction="center", align="center")
diag += Label("Execution Plane", engine_pool, style="text", fillColor="none", direction="center", align="center")