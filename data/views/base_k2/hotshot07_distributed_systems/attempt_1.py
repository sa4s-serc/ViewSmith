from diagrams import Diagram
from diagrams.aws.compute import EC2
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import Internet
from diagrams.onprem.network import Nginx
from diagrams.onprem.ci import CircleCI
from diagrams.onprem.vcs import Github
from diagrams.onprem.programming import Vite
from diagrams.programming.framework import React
from diagrams.programming.framework import Flask
from diagrams.onprem.iac import Ansible
from diagrams.onprem.compute import Server
from diagrams.onprem.container import Docker
from diagrams.k8s.compute import Pod
from diagrams.k8s.network import Service
from diagrams.k8s.clusterconfig import HPA
from diagrams.generic.blank import Blank

with Diagram("Athlete Doping Testing System - Distributed Microservices Architecture", filename="athlete_testing_system", direction="LR", outformat="png"):
    internet = Internet("Internet Users")

    # Frontend
    frontend_container = Docker("Frontend Container")
    frontend_container << React("React + MUI Frontend\n(Testrr)")

    # CI/CD
    github = Github("GitHub Repository")
    github_output = github >> CircleCI("GitHub Actions CI/CD")

    # Deployment
    ansible = Ansible("Deployment Scripts\n(deploy-cluster.sh / deploy-local.sh)")
    k8s_cluster = Server("Kubernetes Cluster")
    k8s_cluster << Pod("Athlete Testing Microservices")
    hpa = HPA("HPA: 1-3 Replicas\n(CPU 50%)")
    hpa >> Pod("Scalable Backend Services")

    # Backend services
    frontend_container >> Nginx("Nginx Load Balancer\nStatic IP: 20.224.88.180")

    auth_service = Flask("auth-service\nJWT + bcrypt")
    account_service = Flask("account-service")
    availability_service = Flask("athlete-availability-service")
    schedule_service = Flask("schedule-athlete-test-service")
    results_service = Flask("view-test-results-service")

    backend_cluster = Pod("Backend Microservices\n(Kubernetes Deployments)")

    auth_service << backend_cluster
    account_service << backend_cluster
    availability_service << backend_cluster
    schedule_service << backend_cluster
    results_service << backend_cluster

    # Data layer
    dynamodb = DynamoDB("AWS DynamoDB\nTables: Auth, UserProfile,\nAthleteAvailability, AthleteTest,\nCountryAdo")

    # Connections: frontend to backend services
    frontend_container >> auth_service
    frontend_container >> account_service
    frontend_container >> availability_service
    frontend_container >> schedule_service
    frontend_container >> results_service

    # Backend services to database
    auth_service >> dynamodb
    account_service >> dynamodb
    availability_service >> dynamodb
    schedule_service >> dynamodb
    results_service >> dynamodb

    # Deployment flow
    github >> ansible >> k8s_cluster
    frontend_container << internet
    internet >> frontend_container

    # Data seeding
    country_data = Blank("WADA Country Data\n(250+ Countries)")
    country_data >> dynamodb

    # Load testing
    load_test = CircleCI("SpeedScale Load Testing\n(100,000 Concurrent Logins)")
    load_test >> auth_service

    # AWS Secrets
    aws_secrets = Blank("AWS Secrets\n(K8s Secrets Injection)")
    aws_secrets >> backend_cluster

    # Styling note
    frontend_container.attr(color="lightblue", fontcolor="darkblue")
    backend_cluster.attr(color="lightgreen", fontcolor="darkgreen")
    dynamodb.attr(color="orange", fontcolor="darkorange")