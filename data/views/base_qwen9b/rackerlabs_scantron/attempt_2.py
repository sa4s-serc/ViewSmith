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
from diagrams.onprem.devops import Git

with Diagram("Scantron: Master-Worker Architecture", show=False, direction="TB"):
    with Cluster("Control Plane (Master)"):
        # Frontend & API
        web_nginx = Nginx("Nginx Web Server")
        django_app = Django("Django Console")
        django_api = Django("Django REST API")
        
        # Data & State
        db_postgres = PostgreSQL("PostgreSQL DB")
        queue_redis = Redis("Redis (RQ Queue)")
        storage_nfs = NFS("NFS Share")
        monitoring_cloudwatch = Cloudwatch("CloudWatch")
        
        # Logic & Automation
        ansible = Ansible("Ansible Infra")
        git_repo = Git("Git Repo")
        scheduler = Cron("Scan Scheduler")
        extractor = Python("Target Extractor")
        processor = Python("Result Processor")
        
        # Flow: Web -> API -> DB/Queue
        web_nginx >> django_app
        django_app >> django_api
        django_api >> db_postgres
        django_api >> queue_redis
        
        # Flow: Automation & Logic
        ansible >> django_app
        ansible >> db_postgres
        ansible >> queue_redis
        git_repo >> ansible
        
        # Flow: Scheduling & Processing
        scheduler >> django_api
        django_api >> extractor
        extractor >> queue_redis
        queue_redis >> processor
        processor >> Filesystem("Processed CSV") >> monitoring_cloudwatch

    with Cluster("Data Plane (Workers)"):
        engine_worker = Python("Engine Worker")
        nmap_bin = Python("Nmap Binary")
        masscan_bin = Python("Masscan Binary")
        ssh_tunnel = SSH("Reverse SSH Tunnel")
        worker_storage = NFS("Worker NFS Mount")
        
        # Flow: Execution
        engine_worker >> nmap_bin
        engine_worker >> masscan_bin
        engine_worker >> worker_storage
        
        # Flow: Communication with Master
        ssh_tunnel >> engine_worker:style="bold"
        engine_worker >> ssh_tunnel:style="bold"
        engine_worker >> django_api:label="REST API / Results"
        django_api >> engine_worker:label="REST API / Jobs"

    # Cross-cluster connections
    django_api >> engine_worker:label="REST API / Jobs"
    engine_worker >> django_api:label="REST API / Results"
    django_api >> ssh_tunnel:style="solid",label="Health Check"
    ssh_tunnel >> engine_worker:style="solid",label="Heartbeat"
    worker_storage >> processor:label="Raw Data Ingestion"