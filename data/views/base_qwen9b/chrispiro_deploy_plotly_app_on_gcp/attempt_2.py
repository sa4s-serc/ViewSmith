from diagrams import Application, Cluster, Data, Edge, Graph, Node, Storage, Web
from diagrams import Direction
from diagrams.aws.ml import SageMaker
from diagrams.gcp import AppEngine, CloudStorage, BigQuery
from diagrams.gcp.compute import CloudBuild
from diagrams.programming.framework import Dash
from diagrams.generic.os import Linux
from diagrams.data_processing import Pandas
from diagrams.generic.web import HTML, CSS

# Create the graph
arch_view = Graph("Plotly Dash Deployment on GCP", direction=Direction.TOP_DOWN)

# --- Client Layer ---
with Cluster("Client Layer"):
    user_html = HTML("Browser/Client Browser")
    app_engine_flex = AppEngine("App Engine Flex Instance")
    
    # Styling for client layer
    user_html = user_html.fill("lightblue")
    app_engine_flex = app_engine_flex.fill("lightyellow")

# --- Application Logic Layer (Internal to Container) ---
with Cluster("Container Runtime (Linux)":
    with Cluster("Web Application Framework"):
        dash_app = Dash("dash_app.py", "Main Dash App")
        dash_style = CSS("style.css", "UI Styling")
        
        # Data Processing Logic
        data_loader = Pandas("load_data.py", "Data Ingestion & Merge")
        chart_factory = Pandas("create_charts.py", "Visualization Factory")
        
    # Internal Data Flow within container
    dash_app = dash_app >> data_loader
    data_loader = data_loader >> chart_factory
    chart_factory = chart_factory >> dash_app
    
    # Styling for app logic
    dash_app = dash_app.fill("lightgreen")
    data_loader = data_loader.fill("lightcyan")
    chart_factory = chart_factory.fill("lightcyan")

# --- Data Sources Layer (GCP Services) ---
with Cluster("GCP Data Sources"):
    bq_source = BigQuery("BigQuery", "Structured Data Source")
    gcs_source = CloudStorage("Cloud Storage", "Raw Data Blobs")
    
    # Styling for data sources
    bq_source = bq_source.fill("lightblue")
    gcs_source = gcs_source.fill("lightblue")

# --- Deployment & Network Layer ---
with Cluster("Deployment & Networking"):
    # VPC Network representation
    vpc_network = Node("VPC Network (Private IPs)", shape="rrect", fill="lightgrey")
    
    # Build Pipeline
    cloud_build = CloudBuild("Cloud Build", "CI/CD Pipeline")
    
    # Styling
    vpc_network = vpc_network.fill("lightgrey")
    cloud_build = cloud_build.fill("lightgrey")

# --- Connections ---

# 1. Client to Deployment
user_html = user_html >> app_engine_flex

# 2. App Engine to Data Sources (Direct VPC peering implied)
app_engine_flex = app_engine_flex >> bq_source
app_engine_flex = app_engine_flex >> gcs_source

# 3. Internal App Flow (Data -> Charts -> UI)
# This is already defined inside the Cluster context above, but we ensure visibility
# The edges inside the cluster are auto-laid out

# 4. CI/CD Pipeline
cloud_build = cloud_build >> app_engine_flex

# 5. Network Security (VPC)
# Visualizing that App Engine operates within/connected to VPC
vpc_network = app_engine_flex + " (VPC Isolated)"
vpc_network = bq_source + " (VPC Isolated)"
vpc_network = gcs_source + " (VPC Isolated)"

# 6. Add Annotations for Metadata
# - Factory Pattern in Charts
chart_factory += "Factory Pattern\n(Choropleth, Line, Pie)"

# - Stateless Data Loading
data_loader += "Stateless Functions\n(Merges BigQuery + GCS)"

# - Interactive UI
dash_app += "Interactive UI\n(Plotly DCC)"

# - Python 3.7 Runtime
app_engine_flex += "Python 3.7 Runtime\nCustom Container"

# - Data Fabric Pattern
bq_source += "Analytics Tier"
gcs_source += "Archival Tier"

# Generate the image
arch_view.render("plotly_dash_gcp_architecture.png", watch=True)