from diagrams import Diagram, Cluster
from diagrams.onprem.web import Django, Nginx
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import Redis, Rabbitmq
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import SSH, NFS
from diagrams.onprem.ci import Ansible
from diagrams.programming.language import Python
from diagrams.programming.framework import Flask
from diagrams.onprem.system import Cron
from diagrams.onprem.storage import Filesystem
from diagrams.onprem.managementmonitoring import Prometheus, Grafana
from diagrams.onprem.devops import Git

with Diagram("Scantron: Master-Worker Architecture", show=False):
    with Cluster("Control Plane (Console)"):
        web_nginx = Nginx("Nginx LB")
        django_app = Django("Django API")
        db_postgres = PostgreSQL("PostgreSQL")
        queue_redis = Redis("Redis/RQ")
        scheduler_cron = Cron("Scheduler")
        extractor = Python("Extract Targets")
        result_processor = Python("Result Processor")
        
        web_nginx >> django_app
        django_app >> db_postgres
        django_app >> queue_redis
        django_app >> extractor
        queue_redis >> result_processor
        
        with Cluster("Infrastructure & Infra"):
            ansible = Ansible("Ansible")
            firewall = Firewall("Firewall")
            git_repo = Git("Git Repo")
            
            ansible >> django_app
            ansible >> db_postgres
            ansible >> queue_redis
            git_repo >> ansible

    with Cluster("Data Plane (Engines)"):
        engine_worker = Python("Engine Worker")
        nmap_bin = Python("Nmap Binary")
        masscan_bin = Python("Masscan Binary")
        ssh_tunnel = SSH("Reverse SSH Tunnel")
        nfs_share = NFS("NFS Share")
        
        engine_worker >> nmap_bin
        engine_worker >> masscan_bin
        engine_worker >> ssh_tunnel
        engine_worker >> nfs_share

    # Connections between Control and Data Plane
    django_app >> engine_worker:label="REST API / Jobs"
    engine_worker >> django_app:label="REST API / Results"
    django_app >> ssh_tunnel:label="Health Check (via Tunnel)"
    ssh_tunnel >> engine_worker:label="Health Check / Data Retrieval"
    nfs_share >> result_processor:label="Raw Data Ingestion"
    
    # Visual styling hints via labels
    engine_worker << label="Worker Cluster"
    nmap_bin << label="Scanning Binaries"
    masscan_bin << label="Scanning Binaries"