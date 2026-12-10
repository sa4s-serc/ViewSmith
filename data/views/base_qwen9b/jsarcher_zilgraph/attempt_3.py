from diagrams import Diagram, Cluster
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import Database, DocumentStore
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
        Filebeat() >> Database("Elasticsearch - Raw Logs")
        zilswap_logic >> DocumentStore("MongoDB - Aggregated Metrics")
        zilswap_logic >> DocumentStore("MongoDB - Token Configs")

    with Cluster("Visualization & Reporting"):
        with Cluster("Bokeh Custom Charts"):
            pie_chart = Python("pie/main.py")
            table_chart = Python("table/main.py")
            
            pie_chart >> DocumentStore("Liquidity Data")
            table_chart >> DocumentStore("Market Data")
        
        with Cluster("Dashboards & Monitoring"):
            kibana = APIServer("Kibana Dashboard")
            grafana = Grafana("Grafana Monitoring")
            flask_app = Flask("Custom Flask App")
            
            kibana >> Database()
            grafana >> DocumentStore()
            flask_app >> DocumentStore()
            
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
    
    crawler >> Database()
    zilswap_logic >> DocumentStore("OHLC/APY Data")
    zilswap_logic >> DocumentStore("Config Schema")
    
    zillog >> DocumentStore("Live State")
    
    Database() >> kibana
    DocumentStore("Aggregated Metrics") >> pie_chart
    DocumentStore("Aggregated Metrics") >> table_chart
    DocumentStore("Live State") >> flask_app
    DocumentStore("Live State") >> grafana