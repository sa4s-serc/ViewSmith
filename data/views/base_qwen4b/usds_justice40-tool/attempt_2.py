from diagrams import CL
from diagrams.aws.general import Client
from diagrams.aws.general import Internet
from diagrams.aws.security import IAM
from diagrams.aws.compute import EC2
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.analytics import Athena
from diagrams.aws.network import ElasticLoadBalancing
from diagrams.aws.network import Route53
from diagrams.aws.management import CloudFormation
from diagrams.programming.language import Python
from diagrams.programming.framework import React
from diagrams.gis.javascript import MapLibre
from diagrams.programming.workflow import Airflow
from diagrams.programming.workflow import NiFi
from diagrams.oci.security import IdentityAndAccessManagement
from diagrams.azure.compute import AppServices
from diagrams.k8s.controlplane import Kubelet
from diagrams.oci.monitoring import CloudHealth
from diagrams.oci.database import AutonomousDatabase

# Define the architecture view
arch_view = CL("Justice40 Tool Architecture View", "A polyglot, decoupled system separating Client, Data Pipeline, and Infrastructure")

# 1. Client/Application Layer (Frontend)
frontend_node = CL("Client Application (Gatsby/React)", "MapLibre GL JS, USWDS", fill="#e1f5fe", style="strokeWidth:2px")
map_libre_node = CL("Visualization Engine", "MapLibre GL JS", fill="#81d4fa", style="strokeWidth:2px")
data_panel_node = CL("Data Panel", "DAC Logic & Methodology", fill="#fff9c4", style="strokeWidth:2px")

# 2. Data Processing & ETL Layer (Backend - Python)
python_node = CL("Data Processing (Python/Pandas)", "ETL & Scoring Engine", fill="#ffcc80", style="strokeWidth:2px")
etl_node = CL("ETL Pipeline", "Census ACS, EPA, CDC", fill="#ffab91", style="strokeWidth:2px")
tile_gen_node = CL("Tile Generation", "Tippecanoe CLI", fill="#ff8a65", style="strokeWidth:2px")

# 3. Infrastructure & Orchestration Layer
aws_infra = CL("AWS Infrastructure", "S3, CloudFront, EC2", fill="#90caf9", style="strokeWidth:2px")
s3_node = CL("Data Storage", "AWS S3 (Versioned)", fill="#64b5f6", style="strokeWidth:2px")
cloudfront_node = CL("Content Delivery", "CloudFront", fill="#42a5f5", style="strokeWidth:2px")
gcp_infra = CL("Hosting & Ops", "Geoplatform.gov", fill="#c5cae9", style="strokeWidth:2px")
k8s_node = CL("Orchestration", "Docker/Kubernetes", fill="#90a4ae", style="strokeWidth:2px")

# 4. Security & Management
iam_node = CL("Identity & Access", "IAM/Identity Provider", fill="#b3e5fc", style="strokeWidth:2px")
cf_node = CL("Infrastructure as Code", "CloudFormation", fill="#90caf9", style="strokeWidth:2px")

# 5. Connections and Data Flow
# Client -> MapLibre
frontend_node -> map_libre_node
# MapLibre -> S3 (Tile Data)
map_libre_node -> s3_node
# MapLibre -> CloudFront (CDN)
map_libre_node -> cloudfront_node
# CloudFront -> Internet (Users)
cloudfront_node -> Internet
# Frontend -> IAM (Auth)
frontend_node -> IAM
# Frontend -> CloudFormation (Deployment)
frontend_node -> cf_node
# Python -> ETL -> Tile Gen
python_node -> etl_node
etl_node -> tile_gen_node
# Tile Gen -> S3
tile_gen_node -> s3_node
# S3 -> CloudFormation (Deployment)
s3_node -> cf_node
# Python -> CloudWatch (Monitoring)
python_node -> CloudWatch
# AWS -> GCP (Hosting)
aws_infra -> gcp_infra
# AWS -> K8s (Orchestration)
aws_infra -> k8s_node
# K8s -> Python (Deployment)
k8s_node -> python_node
# GCP -> IAM (Security)
gcp_infra -> IAM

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