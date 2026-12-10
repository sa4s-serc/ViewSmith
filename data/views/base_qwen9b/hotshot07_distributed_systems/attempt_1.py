from diagrams import Block, Cluster, Diagram
from diagrams.onprem.client import Users
from diagrams.onprem.network import Nginx, LoadBalancer
from diagrams.onprem.cloud import AWS, Azure
from diagrams.onprem.database import DynamoDB
from diagrams.onprem.container import Kubernetes
from diagrams.programming.language import Python, React
from diagrams.programming.web import Flask
from diagrams.onprem.security import SecretManager

# Define Blocks for logical grouping
client_block = Block("Client", style="folder")
infra_block = Block("Infrastructure & Orchestration", style="folder")
backend_block = Block("Backend Microservices", style="folder")
data_block = Block("Data Layer", style="folder")
frontend_block = Block("Frontend Application", style="folder")

# Define Nodes
user_node = Users("Athletes, Testers, Admins")
nginx_node = Nginx("Nginx (Static Serve/Proxy)")
cloud_node = AWS("AWS Cloud")
azure_lb_node = Azure("Azure Load Balancer")
k8s_node = Kubernetes("Kubernetes Cluster")
aws_secret_node = SecretManager("AWS Credentials Secret")

# Microservice Nodes
auth_svc = Flask("Auth Service")
account_svc = Flask("Account Service")
avail_svc = Flask("Availability Service")
schedule_svc = Flask("Schedule Test Service")
results_svc = Flask("View Results Service")

# Frontend Node
react_app = React("React SPA (MUI) with Nginx")

# Database Nodes
dynamo_profile = DynamoDB("UserProfile")
dynamo_auth = DynamoDB("Auth Table")
dynamo_avail = DynamoDB("AthleteAvailability")
dynamo_test = DynamoDB("AthleteTest")
dynamo_country = DynamoDB("CountryAdo (GSI)")

# Create Diagram
with Diagram("International Doping Testing System - Microservices Architecture", show=False):
    # --- Client Layer ---
    user_node >> Nginx("Nginx Config (CORS/Proxy)")
    
    # --- Infrastructure Layer ---
    Nginx("Nginx Config (CORS/Proxy)") >> Azure("Azure Load Balancer")
    Azure("Azure Load Balancer") >> k8s_node
    k8s_node >> aws_secret_node
    
    # --- Microservices Layer ---
    auth_svc
    account_svc
    avail_svc
    schedule_svc
    results_svc
    
    # Frontend Deployment
    react_app >> Nginx("Nginx Config (CORS/Proxy)")
    
    # --- Data Layer ---
    dynamo_profile
    dynamo_auth
    dynamo_avail
    dynamo_test
    dynamo_country
    
    # --- Connections & Flows ---
    
    # Client to Frontend
    user_node >> react_app
    
    # Frontend to Backend (via Nginx/LoadBalancer)
    react_app >> auth_svc
    react_app >> account_svc
    react_app >> avail_svc
    react_app >> schedule_svc
    react_app >> results_svc
    
    # Service Interactions (Orchestration)
    schedule_svc >> auth_svc
    schedule_svc >> avail_svc
    schedule_svc >> results_svc
    
    # Database Interactions
    auth_svc >> dynamo_auth
    account_svc >> dynamo_profile
    account_svc >> dynamo_country
    avail_svc >> dynamo_avail
    schedule_svc >> dynamo_avail
    schedule_svc >> dynamo_test
    results_svc >> dynamo_test
    
    # K8s & Cloud Context
    k8s_node >> auth_svc
    k8s_node >> account_svc
    k8s_node >> avail_svc
    k8s_node >> schedule_svc
    k8s_node >> results_svc
    
    cloud_node >> dynamo_profile
    cloud_node >> dynamo_auth
    cloud_node >> dynamo_avail
    cloud_node >> dynamo_test
    cloud_node >> dynamo_country