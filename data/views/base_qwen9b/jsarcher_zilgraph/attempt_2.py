from diagrams import Diagram, Cluster
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import Elasticsearch, MongoDB
from diagrams.k8s.controlplane import APIServer
from diagrams.onprem.monitoring import Grafana
from diagrams.programming.language import Python, JavaScript
from diagrams.onprem.logging import Filebeat
from diagrams.generic.os import Linux
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.container import Docker
from diagrams.onprem.security import Certbot
from diagrams.generic.network import Internet
from diagrams.onprem.iac import Terraform
from diagrams.onprem.workflow import Airflow
from diagrams.programming.framework import Flask
from diagrams.onprem.web import Apache
from diagrams.onprem.queue import Kafka
from diagrams.onprem.certificates import LetsEncrypt
from diagrams.onprem.iac import DockerCompose
from diagrams.aws.compute import Lambda

with Diagram("Zilgraph Blockchain Analytics Architecture", show=False):

    with Cluster("External Infrastructure"):
        internet = Internet()
        seed_node = APIServer("Zilliqa Seed Node")
        github = GitHubActions()
        certbot = Certbot()

    with Cluster("Reverse Proxy & Security Layer"):
        nginx = Nginx()
        letsencrypt = LetsEncrypt()
        
        nginx >> internet
        letsencrypt >> nginx
        certbot >> letsencrypt

    with Cluster("Data Ingestion & ETL Pipeline"):
        with Cluster("Crawling & Extraction"):
            crawler = Python("zilcrawl.py")
            zillog = Python("zillog.py")
            ziltx = Python("ziltx.py")
            
            crawler >> seed_node
            zillog >> seed_node
            ziltx >> seed_node
        
        with Cluster("Processing & Logic"):
            zilswap_logic = Python("zilswap.py")
            zilswap_logic >> crawler
            zilswap_logic >> zillog
        
        crawler >> Filebeat()
        Filebeat() >> Elasticsearch("Raw Logs & Events")
        zilswap_logic >> MongoDB("Aggregated Metrics")
        zilswap_logic >> MongoDB("Token Configs")

    with Cluster("Visualization & Reporting"):
        with Cluster("Bokeh Custom Charts"):
            pie_chart = Python("pie/main.py")
            table_chart = Python("table/main.py")
            
            pie_chart >> MongoDB("Liquidity Data")
            table_chart >> MongoDB("Market Data")
        
        with Cluster("Dashboards & Monitoring"):
            kibana = APIServer("Kibana Dashboard")
            grafana = Grafana("Grafana Monitoring")
            flask_app = Flask("Custom Flask App")
            
            kibana >> Elasticsearch()
            grafana >> MongoDB()
            flask_app >> MongoDB()
            
            pie_chart >> flask_app
            table_chart >> flask_app

    with Cluster("Infrastructure Management"):
        docker = Docker("Compose/Container")
        terraform = Terraform()
        
        terraform >> docker
        docker >> Linux("Worker Nodes")

    # Data Flow Connections
    seed_node >> crawler
    seed_node >> zilswap_logic
    seed_node >> zillog
    seed_node >> ziltx
    
    crawler >> Elasticsearch()
    zilswap_logic >> MongoDB("OHLC/APY Data")
    zilswap_logic >> MongoDB("Config Schema")
    
    zillog >> MongoDB("Live State")
    
    Elasticsearch() >> kibana
    MongoDB("Aggregated Metrics") >> pie_chart
    MongoDB("Aggregated Metrics") >> table_chart
    MongoDB("Live State") >> flask_app
    MongoDB("Live State") >> grafana