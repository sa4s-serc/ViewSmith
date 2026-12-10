from diagrams import Diagram, Cluster
from diagrams.onprem.web import Django, Nginx
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import Redis
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import SSH, NFS
from diagrams.onprem.ci import Ansible
from diagrams.programming.language import Python
from diagrams.onprem.system import Cron
from diagrams.onprem.storage import Filesystem
from diagrams.aws.management import Cloudwatch

with Diagram("Scantron: Master-Worker Architecture", show=False, direction="TB"):
    
    # Define Styles
    style_master = "fill:#e1f5fe;stroke:#01579b;stroke-width:2px"
    style_worker = "fill:#fff3e0;stroke:#e65100;stroke-width:2px"
    style_infra = "fill:#f3e5f5;stroke:#4a148c;stroke-width:2px"
    style_data = "fill:#e8f5e9;stroke:#1b5e20;stroke-width:2px"

    with Cluster("Control Plane (Master)", style=style_master):
        # Frontend & API Layer
        web_nginx = Nginx("Nginx Web Server", style="fill:#fff")
        django_app = Django("Django Console", style="fill:#fff")
        django_api = Django("Django REST API", style="fill:#fff")
        
        # Data & State Management
        db_postgres = PostgreSQL("PostgreSQL DB", style="fill:#fff")
        queue_redis = Redis("Redis (RQ Queue)", style="fill:#fff")
        storage_nfs = NFS("NFS Share", style="fill:#fff")
        # monitoring_cloudwatch = Cloudwatch("CloudWatch") # Removed to fix import error
        
        # Logic & Automation Layer
        ansible = Ansible("Ansible Infra", style="fill:#fff")
        git_repo = Git("Git Repo")
        scheduler = Cron("Scan Scheduler", style="fill:#fff")
        extractor = Python("Target Extractor", style="fill:#fff")
        processor = Python("Result Processor", style="fill:#fff")
        
        # Internal Flows
        web_nginx >> django_app
        django_app >> django_api
        django_api >> db_postgres
        django_api >> queue_redis
        ansible >> django_app
        ansible >> db_postgres
        ansible >> queue_redis
        git_repo >> ansible
        scheduler >> django_api
        django_api >> extractor
        extractor >> queue_redis
        queue_redis >> processor
        processor >> Filesystem("Processed CSV")

    with Cluster("Data Plane (Workers)", style=style_worker):
        engine_worker = Python("Engine Worker", style="fill:#fff")
        nmap_bin = Python("Nmap Binary", style="fill:#fff")
        masscan_bin = Python("Masscan Binary", style="fill:#fff")
        ssh_tunnel = SSH("Reverse SSH Tunnel", style="fill:#fff")
        worker_storage = NFS("Worker NFS Mount", style="fill:#fff")
        
        # Internal Flows
        engine_worker >> nmap_bin
        engine_worker >> masscan_bin
        engine_worker >> worker_storage
        
        # Critical Connector: SSH Tunnel (Umbilical Cord)
        ssh_tunnel >> engine_worker
        engine_worker >> ssh_tunnel

    # Cross-cluster Communication & Data Flow
    django_api >> engine_worker:label="REST API / Jobs"
    engine_worker >> django_api:label="REST API / Results"
    django_api >> ssh_tunnel:label="Health Check"
    ssh_tunnel >> engine_worker:label="Heartbeat"
    worker_storage >> processor:label="Raw Data Ingestion"
    
    # Infrastructure & Security Boundary
    firewall = Firewall("Firewall", style="fill:#fff")
    firewall >> ssh_tunnel
    firewall >> storage_nfs
    ssh_tunnel >> firewall:label="Reverse Tunnel"