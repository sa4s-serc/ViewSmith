import os
import diagrams
from diagrams import Cluster, Edge

from diagrams.gcp.compute import AppEngine, ComputeEngine
from diagrams.gcp.storage import GCS
from diagrams.gcp.analytics import BigQuery
from diagrams.gcp.network import CloudLoadBalancing
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.programming.framework import Python, Dash
from diagrams.programming.database import MySQL
from diagrams.programming.language import Shell
from diagrams.programming.flowchart import Action, Decision


with diagrams.Component("World Population Dashboard - GCP App Engine Deployment", filename="architecture"):
    with Cluster("Client Layer"):
        user = User("Browser User")
        internet = Internet("Internet")
        user >> Edge(color="lightblue", label="HTTPS") << internet
        user << Edge(color="lightblue", label="HTTPS") >> internet

    with Cluster("Deployment / Compute Layer (GCP App Engine Flexible Environment)"):
        app = AppEngine("App Engine\nFlexible Environment")
        app.configure(size=(1, 3))
        engine = ComputeEngine("Compute Engine\n1 vCPU / 1 GB / 10 GB Disk")
        app << Edge(label="runs on") >> engine

    with Cluster("Data Layer"):
        bigquery = BigQuery("BigQuery\n(primary source, H1)")
        gcs = GCS("Cloud Storage\n(second half)")
        local = MySQL("Local CSV\nfallback")
        load = Action("load_data.py\n(Data Access)")
        charts = Action("create_charts.py\n(Visualization)")
        dash = Action("dash_app.py\n(Application)")
        load << Edge(label="queries", style="-", color="green") << bigquery
        load << Edge(label="reads", style="-", color="green") << gcs
        load << Edge(label="fallback", style="-", color="green") << local
        load << Edge(label="returns merged df") >> charts
        charts << Edge(label="creates 3 figures", style="-", color="blue") >> dash
        dash << Edge(label="serves", style="-", color="red") << app

    with Cluster("Deployment Package (Source Repository)"):
        shell = Shell("gcloud deploy")
        repo = Action("test_plotly_charts.ipynb")
        repo << Edge(label="builds", style="-", color="gray") >> shell
        shell << Edge(label="deploys", style="-", color="gray") >> app

    with Cluster("Interactive Behavior"):
        decision = Decision("Country selected\n(dropdown)")
        charts << Edge(label="restyle", style="-", color="purple") >> decision
        decision << Edge(label="updates Chart 2", style="-", color="purple") >> charts

if os.environ.get("CI"):
    diagrams.show("architecture.png")
else:
    diagrams.draw("architecture.png")