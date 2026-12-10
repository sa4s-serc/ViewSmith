from diagrams import CLD, Cloud
from diagrams.aws.business import A4B
from diagrams.aws.database import DDB
from diagrams.aws.network import ALB, ELB
from diagrams.azure.compute import AKS
from diagrams.programming.framework import Flask, React
from diagrams.programming.language import Python
from diagrams.onprem.network import Nginx

# Define components
frontend = React("Frontend (React/MUI SPA)", style="fill:#cce5ff")
nginx = Nginx("Nginx (Reverse Proxy)", style="fill:#f0f0f0")
alb = ALB("AWS Application Load Balancer", style="fill:#f8d7da")
k8s_cluster = AKS("Kubernetes Cluster (AWS)", style="fill:#e2e6ea")
auth_service = Flask("auth-service", style="fill:#f8d7da", label="JWT, Security")
account_service = Flask("account-service", style="fill:#d4edda", label="User Lifecycle")
availability_service = Flask("athlete-availability-service", style="fill:#d4edda", label="Scheduling")
schedule_service = Flask("schedule-athlete-test-service", style="fill:#f8d7da", label="Atomic TXs")
results_service = Flask("view-test-results-service", style="fill:#d4edda", label="Caching, Aggregation")
dynamodb = DDB("AWS DynamoDB", shape="DynamoDB", style="fill:#fff9c4")

# Define relationships
# External to Internal
frontend ~~> nginx
nginx ~~> alb
alb ~~> auth_service
alb ~~> account_service
alb ~~> availability_service
alb ~~> schedule_service
alb ~~> results_service

# Services to Database
auth_service ~~> dynamodb
account_service ~~> dynamodb
availability_service ~~> dynamodb
schedule_service ~~> dynamodb
results_service ~~> dynamodb

# Kubernetes Cluster Integration
k8s_cluster ~~> auth_service
k8s_cluster ~~> account_service
k8s_cluster ~~> availability_service
k8s_cluster ~~> schedule_service
k8s_cluster ~~> results_service
k8s_cluster ~~> nginx

# DynamoDB Indexing
dynamodb ~~> "GSI (Country)"
dynamodb ~~> "GSI (Email)"
dynamodb ~~> "GSI (TesterID)"

# Styling and layout
CLD("Athlete Doping Testing System Architecture").show_nodes([
    frontend, nginx, alb, k8s_cluster, auth_service, account_service, availability_service, schedule_service, results_service, dynamodb
])
CLD("Athlete Doping Testing System Architecture").show_edges([
    (frontend, nginx),
    (nginx, alb),
    (alb, auth_service),
    (alb, account_service),
    (alb, availability_service),
    (alb, schedule_service),
    (alb, results_service),
    (auth_service, dynamodb),
    (account_service, dynamodb),
    (availability_service, dynamodb),
    (schedule_service, dynamodb),
    (results_service, dynamodb),
    (k8s_cluster, auth_service),
    (k8s_cluster, account_service),
    (k8s_cluster, availability_service),
    (k8s_cluster, schedule_service),
    (k8s_cluster, results_service),
    (k8s_cluster, nginx),
    (dynamodb, "GSI (Country)"),
    (dynamodb, "GSI (Email)"),
    (dynamodb, "GSI (TesterID)")
])
CLD("Athlete Doping Testing System Architecture").set_style("fillcolor:#e0f7fa")