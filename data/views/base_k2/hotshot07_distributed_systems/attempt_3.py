from diagrams import Diagram, Edge
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import Internet
from diagrams.onprem.network import Nginx
from diagrams.onprem.ci import CircleCI
from diagrams.onprem.vcs import Github
from diagrams.onprem.programming import Vite
from diagrams.programming.framework import React, Flask
from diagrams.onprem.container import Docker
from diagrams.k8s.compute import Pod
from diagrams.k8s.network import Service
from diagrams.k8s.clusterconfig import HPA
from diagrams.generic.blank import Blank

with Diagram("Athlete Doping Testing System - Distributed Microservices Architecture", filename="athlete_testing_system", direction="TB", outformat="png"):
    internet = Internet("Internet Users")

    # Frontend
    frontend_container = Docker("Frontend Container")
    frontend_container << React("React + MUI Frontend\n(Testrr)")
    vite = Vite("Vite Dev Server")

    # CI/CD
    github = Github("GitHub Repository")
    github_output = github >> CircleCI("GitHub Actions CI/CD")

    # Deployment
    k8s_cluster = Pod("Kubernetes Cluster")
    hpa = HPA("HPA: 1-3 Replicas (CPU 50%)")

    # Backend services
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

    # Web serving
    nginx = Nginx("Nginx Load Balancer\nStatic IP: 20.224.88.180")
    frontend_container >> nginx

    # Connections: frontend to backend services
    for svc in [auth_service, account_service, availability_service, schedule_service, results_service]:
        frontend_container >> svc

    # Backend services to database
    for svc in [auth_service, account_service, availability_service, schedule_service, results_service]:
        svc >> dynamodb

    # Deployment flow
    github >> CircleCI("CI/CD Pipeline")
    CircleCI("CI/CD Pipeline") >> k8s_cluster
    hpa >> backend_cluster

    # Frontend user flow
    frontend_container << internet
    internet >> frontend_container

    # Data seeding
    country_data = Blank("WADA Country Data\n(250+ Countries)")
    country_data >> dynamodb

    # Load testing
    load_test = CircleCI("SpeedScale Load Testing\n(100,000 Concurrent Logins)")
    load_test >> auth_service

    # Styling
    frontend_container.attr(color="lightblue", fontcolor="darkblue")
    backend_cluster.attr(color="lightgreen", fontcolor="darkgreen")
    dynamodb.attr(color="orange", fontcolor="darkorange")