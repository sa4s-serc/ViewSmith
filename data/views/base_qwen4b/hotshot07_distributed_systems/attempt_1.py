from diagrams import CLD, Cloud
from diagrams.aws.business import A4B
from diagrams.aws.database import DDB, DynamoDBGSI, DynamoDBItem, DynamoDBTable
from diagrams.aws.network import ELB, ALB
from diagrams.azure.compute import AKS
from diagrams.programming.framework import Flask, React
from diagrams.programming.language import Python
from diagrams.azure.web import AppService
from diagrams.onprem.network import Nginx
from diagrams.generic.os import Linux

# Define components
auth_service = A4B("auth-service", style="fill:#f8d7da")
account_service = A4B("account-service", style="fill:#d4edda")
availability_service = A4B("availability-service", style="fill:#d4edda")
schedule_service = A4B("schedule-athlete-test-service", style="fill:#f8d7da")
results_service = A4B("view-test-results-service", style="fill:#d4edda")
frontend = React("Frontend (React/MUI)", style="fill:#cce5ff")
nginx = Nginx("Nginx", style="fill:#f0f0f0")
k8s_cluster = AKS("Kubernetes Cluster", style="fill:#e2e6ea")
dynamodb = DynamoDB("AWS DynamoDB", shape="DynamoDB", style="fill:#fff9c4")
partition_key = DynamoDBItem("Partition Key (Id)", style="fill:#fff")
gsi_key = DynamoDBGSI("GSI Key (Country/Email)", style="fill:#fff")

# Define relationships
# External to Internal
frontend ~~> nginx
nginx ~~> ELB("Load Balancer")
ELB ~~> auth_service
ELB ~~> account_service
ELB ~~> availability_service
ELB ~~> schedule_service
ELB ~~> results_service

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
dynamodb ~~> partition_key
dynamodb ~~> gsi_key

# Styling and layout
CLD("Athlete Doping Testing System Architecture").show_nodes([
    frontend, nginx, k8s_cluster, dynamodb
])
CLD("Athlete Doping Testing System Architecture").show_edges([
    (frontend, nginx),
    (nginx, ELB),
    (ELB, auth_service),
    (ELB, account_service),
    (ELB, availability_service),
    (ELB, schedule_service),
    (ELB, results_service),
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
    (dynamodb, partition_key),
    (dynamodb, gsi_key)
])
CLD("Athlete Doping Testing System Architecture").set_style("fillcolor:#e0f7fa")