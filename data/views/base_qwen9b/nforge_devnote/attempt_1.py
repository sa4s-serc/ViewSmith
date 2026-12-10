from diagrams import Cluster, Diagram
from diagrams.onprem.client import Users
from diagrams.onprem.language import JavaScript, Coffeescript
from diagrams.onprem.vcs import Git
from diagrams.onprem.webserver import Nginx
from diagrams.onprem.database import CouchDB
from diagrams.onprem.client import Browsers
from diagrams.onprem.security import Firewall
from diagrams.onprem.queue import Redis, RabbitMQ
from diagrams.programming.language import Python
from diagrams.programming.framework import Flask, Django
from diagrams.onprem.ci import Jenkins
from diagrams.onprem.iac import Terraform
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.workflow import Airflow

with Diagram("nforge_devnote Architecture: Git-Backed Wiki", show=False):
    with Cluster("Client Layer"):
        browser = Browsers("Browser")
        ws = Nginx("Web Server")
        client = Users("REST Client")

    with Cluster("API & Application Layer"):
        api = Flask("API (Flask)")
        app = Coffeescript("App Logic (CoffeeScript)")
        wiki = Django("Wiki Engine (Django)")
        auth = Flask("Auth Service")

    with Cluster("Storage & Data Layer"):
        git_repo = Git("Git Repository (.git)")
        cache = Redis("Cache (Redis)")
        queue = RabbitMQ("Message Queue")

    with Cluster("DevOps & Observability"):
        ci = Jenkins("CI/CD (Jenkins)")
        infra = Terraform("Infrastructure as Code")
        lb = LoadBalancer("Load Balancer")
        prom = Prometheus("Metrics (Prometheus)")
        graf = Grafana("Dashboard (Grafana)")
        airflow = Airflow("Workflow Orchestration")

    browser >> ws
    ws >> api
    client >> api
    api >> app
    app >> wiki
    wiki >> git_repo
    wiki >> cache
    app >> queue
    auth >> api
    api >> lb
    lb >> browser
    ci >> app
    infra >> lb
    prom >> graf
    airflow >> ci