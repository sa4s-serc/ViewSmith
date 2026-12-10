from diagrams import CLD, Cloud
from diagrams.aws.business import A4B
from diagrams.aws.database import DDB
from diagrams.aws.network import ALB, ELB
from diagrams.azure.compute import AKS
from diagrams.programming.framework import Flask, React
from diagrams.programming.language import Python
from diagrams.onprem.network import Nginx
from diagrams.k8s.controlplane import K8S
from diagrams.k8s.clusterconfig import HPA

# Define components
frontend = React("Frontend (React/MUI SPA)", style="fill:#cce5ff", label="React, MUI, Axios")
nginx = Nginx("Nginx (Reverse Proxy)", style="fill:#f0f0f0", label="CORS, Static Serve")
alb = ALB("AWS Application Load Balancer", style="fill:#f8d7da", label="Port 80/443")
k8s_cluster = K8S("Kubernetes Cluster (AWS/GCP/Azure)", style="fill:#e2e6ea", label="Workers: 4, HPA 50% CPU")
dynamodb = DDB("AWS DynamoDB", shape="DynamoDB", style="fill:#fff9c4", label="Tables: Auth, Profile, Avail, Test, CountryAdo")

# Backend Services (Flask)
auth_service = Flask("auth-service", style="fill:#f8d7da", label="Security, JWT, Roles")
account_service = Flask("account-service", style="fill:#d4edda", label="User Lifecycle, Bulk Create")
availability_service = Flask("athlete-availability-service", style="fill:#d4edda", label="Time Slots, Locations")
schedule_service = Flask("schedule-athlete-test-service", style="fill:#f8d7da", label="Test Assignment, Atomic TX")
results_service = Flask("view-test-results-service", style="fill:#d4edda", label="Aggregation, Caching")

# CI/CD Pipeline
gh_actions = A4B("GitHub Actions Pipeline", style="fill:#eee", label="Build, Push Docker")

# Define relationships
# External to Internal
frontend >> nginx
nginx >> alb

# Load Balancer to Services
alb >> auth_service
alb >> account_service
alb >> availability_service
alb >> schedule_service
alb >> results_service

# Kubernetes Integration
k8s_cluster >> auth_service
k8s_cluster >> account_service
k8s_cluster >> availability_service
k8s_cluster >> schedule_service
k8s_cluster >> results_service
k8s_cluster >> nginx
k8s_cluster >> dynamodb

# Services to Database
auth_service >> dynamodb
account_service >> dynamodb
availability_service >> dynamodb
schedule_service >> dynamodb
results_service >> dynamodb

# DynamoDB Indexing (GSI)
dynamodb >> "GSI (Country)"
dynamodb >> "GSI (Email)"
dynamodb >> "GSI (TesterID)"

# CI/CD to K8S
gh_actions >> k8s_cluster

# Styling and layout
CLD("Athlete Doping Testing System Architecture").show_nodes([
    frontend, nginx, alb, k8s_cluster, dynamodb, auth_service, account_service, availability_service, schedule_service, results_service, gh_actions
])
CLD("Athlete Doping Testing System Architecture").show_edges([
    (frontend, nginx),
    (nginx, alb),
    (alb, auth_service),
    (alb, account_service),
    (alb, availability_service),
    (alb, schedule_service),
    (alb, results_service),
    (k8s_cluster, auth_service),
    (k8s_cluster, account_service),
    (k8s_cluster, availability_service),
    (k8s_cluster, schedule_service),
    (k8s_cluster, results_service),
    (k8s_cluster, nginx),
    (k8s_cluster, dynamodb),
    (auth_service, dynamodb),
    (account_service, dynamodb),
    (availability_service, dynamodb),
    (schedule_service, dynamodb),
    (results_service, dynamodb),
    (dynamodb, "GSI (Country)"),
    (dynamodb, "GSI (Email)"),
    (dynamodb, "GSI (TesterID)"),
    (gh_actions, k8s_cluster)
])
CLD("Athlete Doping Testing System Architecture").set_style("fillcolor:#e0f7fa")