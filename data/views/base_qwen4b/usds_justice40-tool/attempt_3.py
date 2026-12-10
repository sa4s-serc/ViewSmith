from diagrams import CL
from diagrams.aws.general import Client
from diagrams.aws.security import IAM, Certificate
from diagrams.aws.compute import EC2, Lambda, AppRunner
from diagrams.aws.storage import S3, EFS
from diagrams.gis.javascript import MapLibre
from diagrams.programming.workflow import Airflow
from diagrams.programming.language import Python
from diagrams.programming.framework import React
from diagrams.oci.security import IdentityAndAccessManagement
from diagrams.oci.database import AutonomousDatabase
from diagrams.gcp.network import CloudFront
from diagrams.gcp.analytics import DataCatalog

# Define the architecture view
arch_view = CL("Justice40 Tool Architecture View", "A polyglot, decoupled system separating Client, Data Pipeline, and Infrastructure")

# 1. Client/Application Layer (Frontend)
frontend_node = CL("Client Application (Gatsby/React)", "MapLibre GL JS, USWDS, Int'l Support", fill="#e1f5fe", style="strokeWidth:2px")
map_libre_node = CL("Visualization Engine", "MapLibre GL JS (WebGL)", fill="#81d4fa", style="strokeWidth:2px")
data_panel_node = CL("Data Panel", "DAC Logic & Methodology Display", fill="#fff9c4", style="strokeWidth:2px")

# 2. Data Processing & ETL Layer (Backend - Python)
python_node = CL("Data Processing (Python/Pandas)", "ETL & Scoring Engine", fill="#ffcc80", style="strokeWidth:2px")
etl_node = CL("ETL Pipeline", "Census ACS, EPA, CDC, Tribal Data", fill="#ffab91", style="strokeWidth:2px")
tile_gen_node = CL("Tile Generation", "Tippecanoe CLI (GeoJSON -> MVT)", fill="#ff8a65", style="strokeWidth:2px")
score_engine_node = CL("Scoring Engine", "9-Dimension Scoring Logic", fill="#ff7043", style="strokeWidth:2px")

# 3. Infrastructure & Orchestration Layer
aws_infra = CL("AWS Infrastructure", "S3, CloudFront, EC2", fill="#90caf9", style="strokeWidth:2px")
s3_node = CL("Data Storage", "AWS S3 (Versioned for Rollback)", fill="#64b5f6", style="strokeWidth:2px")
cloudfront_node = CL("Content Delivery", "CloudFront", fill="#42a5f5", style="strokeWidth:2px")
gcp_infra = CL("Hosting & Ops", "Geoplatform.gov", fill="#c5cae9", style="strokeWidth:2px")
k8s_node = CL("Orchestration", "Docker/Kubernetes (Docker Compose)", fill="#90a4ae", style="strokeWidth:2px")
airflow_node = CL("Workflow Orchestration", "Airflow/Tippecanoe", fill="#8d6e63", style="strokeWidth:2px")

# 4. Security & Management
iam_node = CL("Identity & Access", "IAM/Identity Provider", fill="#b3e5fc", style="strokeWidth:2px")
cf_node = CL("Infrastructure as Code", "CloudFormation", fill="#90caf9", style="strokeWidth:2px")
cert_node = CL("Security Certificate", "SSL/TLS Certificates", fill="#f5f5f5", style="strokeWidth:2px")

# 5. External Data Sources
external_sources = CL("External Data Sources", "Census, EPA, CDC, Tribal Lands", fill="#d7ccc8", style="strokeWidth:2px")

# Connections and Data Flow
# Client -> MapLibre
frontend_node -> map_libre_node
# MapLibre -> S3 (Tile Data)
map_libre_node -> s3_node
# MapLibre -> CloudFront (CDN)
map_libre_node -> cloudfront_node
# CloudFront -> Internet (Users)
cloudfront_node -> Client
# Frontend -> IAM (Auth)
frontend_node -> IAM
# Frontend -> CloudFormation (Deployment)
frontend_node -> CF
# Python -> ETL -> Tile Gen
python_node -> etl_node
etl_node -> tile_gen_node
# Tile Gen -> S3
tile_gen_node -> s3_node
# S3 -> CloudFormation (Deployment)
s3_node -> CF
# Python -> CloudWatch (Monitoring)
python_node -> Airflow
# AWS -> GCP (Hosting)
aws_infra -> gcp_infra
# AWS -> K8s (Orchestration)
aws_infra -> k8s_node
# K8s -> Python (Deployment)
k8s_node -> python_node
# GCP -> IAM (Security)
gcp_infra -> IAM
# External -> ETL
external_sources -> etl_node
# ETL -> Score Engine
etl_node -> score_engine_node
# Score Engine -> Tile Gen
score_engine_node -> tile_gen_node
# ETL -> S3 (Raw Data)
etl_node -> s3_node

# Style adjustments for clarity
arch_view.add_style({
    "nodeStyle": {
        "strokeWidth": 2,
        "fillColor": "#ffffff",
        "strokeColor": "#333333",
        "shadowOpacity": 0.2
    },
    "edgeStyle": {
        "strokeWidth": 1.5,
        "strokeColor": "#333333",
        "arrows": "to"
    }
})

# Output the diagram
arch_view.render("justice40_architecture")