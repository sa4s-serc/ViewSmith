from diagrams import Graph
from diagrams import Cluster
from diagrams.aws.compute import AppEngine
from diagrams.gcp.analytics import BigQuery
from diagrams.gcp.storage import CloudStorage
from diagrams.onprem.web import Flask
from diagrams.programming.framework import Dash
from diagrams.programming.language import Python
from diagrams.generic.os import Linux
from diagrams.generic.database import Pandas
from diagrams.generic.web import InteractiveCharts
from diagrams import Direction

# Create the graph
arch_view = Graph("Plotly Dash on GCP Architecture", direction=Direction.TOP_DOWN)

# Client Layer
with Cluster("Client Layer"):
    Client = Node("Users", shape="hexagon", fill="lightblue")
    Browser = Node("Web Browser", shape="hexagon", fill="lightblue")

# Application Layer (App Engine Flex)
with Cluster("App Engine Flex Environment"):
    AppEngineInstance = AppEngine("App Engine Flex Instance")
    DashApp = Dash("dash_app.py", app="Dash Application")
    DataProcessor = Python("load_data.py", app="Data Ingestion Module")
    ChartEngine = Python("create_charts.py", app="Visualization Module")
    
    # Internal Data Flow
    DashApp >> DataProcessor
    DataProcessor >> ChartEngine
    ChartEngine >> DashApp

# Data Sources Layer (GCP)
with Cluster("GCP Data Sources"):
    BigQuerySource = BigQuery("BigQuery", service="BigQuery")
    GCSStorage = CloudStorage("Cloud Storage", bucket="world_population_data")

# Network/Security Layer (Implicit via Flex VPC)
with Cluster("VPC Networking & Security"):
    VPC = Node("VPC Network", shape="rrect", fill="lightgrey")
    VPC << AppEngineInstance
    VPC >> BigQuerySource
    VPC >> GCSStorage

# Connect Client to App
Browser >> AppEngineInstance
Client >> Browser

# Connect App to Data Sources
AppEngineInstance >> BigQuerySource
AppEngineInstance >> GCSStorage

# Add metadata notes via annotations
AppEngineInstance += "Python 3.7 Runtime\nCustom Container"
BigQuerySource += "Structured Analytics Data"
GCSStorage += "Large Binary/CSV Blobs"
DashApp += "Interactive UI (Plotly)\nFactory Pattern"
DataProcessor += "Stateless Functions\nMerges DataFrames"
ChartEngine += "Factory Pattern\nChoropleth, Line, Pie"

# Style adjustments
Client = Client.fill("white")
Browser = Browser.fill("white")
AppEngineInstance = AppEngineInstance.fill("lightyellow")
DashApp = DashApp.fill("lightgreen")
DataProcessor = DataProcessor.fill("lightcyan")
ChartEngine = ChartEngine.fill("lightcyan")
BigQuerySource = BigQuerySource.fill("lightblue")
GCSStorage = GCSStorage.fill("lightblue")
VPC = VPC.fill("lightgrey")