from diagrams import Diagram, Cluster
from diagrams.programming.language import Python, JavaScript
from diagrams.programming.framework import React, Angular, Redux
from diagrams.onprem.web import Nginx, Apache
from diagrams.onprem.database import MySQL, MongoDB
from diagrams.onprem.monitoring import Grafana, Prometheus
from diagrams.onprem.security import Firewall
from diagrams.onprem.iac import Terraform

with Diagram("Front-End Interview Questions Repository Architecture", show_owner=True):
    
    with Cluster("Build & Dev Workflow"):
        terraform = Terraform()
        python_code = Python("Question/Answer/Code")
        js_code = JavaScript("Code Snippets")
        react_comp = React("React Components")
        angular_comp = Angular("Angular Modules")
        terraform >> python_code
        python_code >> js_code
        js_code >> react_comp
        js_code >> angular_comp

    with Cluster("Core Web & Browser Engine"):
        browser = Nginx("Browser Engine")
        rendering = Nginx("Rendering Pipeline")
        network = Nginx("Network & Storage")
        security = Firewall("Security (XSS/TLS)")
        rendering >> browser
        network >> browser
        security >> browser

    with Cluster("Framework Ecosystem"):
        redux_store = Redux("Redux Store")
        react_state = React("React Hooks/State")
        angular_di = Angular("DI & Observables")
        react_state << redux_store
        react_state >> browser
        angular_di >> browser

    with Cluster("Data & Storage Layer"):
        mysql_db = MySQL("MySQL (CMS/Logs)")
        mongo_db = MongoDB("MongoDB (Code Examples)")
        react_comp >> mongo_db
        angular_comp >> mysql_db

    with Cluster("Observability & Maintenance"):
        prometheus = Prometheus("Performance Metrics")
        grafana = Grafana("Visualization & Analytics")
        terraform >> prometheus
        prometheus >> grafana
        grafana >> browser
        grafana >> redux_store