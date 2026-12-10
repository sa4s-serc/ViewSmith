from diagrams import Cluster, Diagram, Edge
from diagrams.onprem.client import Users
from diagrams.onprem.network import Nginx, LoadBalancer
from diagrams.onprem.cloud import AWS
from diagrams.onprem.database import DynamoDB
from diagrams.onprem.container import Kubernetes
from diagrams.programming.language import Python, React
from diagrams.programming.web import Flask
from diagrams.onprem.security import SecretsManager
from diagrams.onprem.queue import Kafka

with Diagram("Hotshot07 International Doping Testing System", show=False, direction="TB"):
    
    # --- Client Layer ---
    Users("Athletes, Testers, Orchestrators", shape="users", split=True)
    
    # --- Infrastructure & Orchestration ---
    Cluster("Infrastructure & Orchestration"):
        LoadBalancer("Azure Load Balancer")
        Kubernetes("Kubernetes Cluster")
        Nginx("Nginx (Proxy/Static Serve)", shape="server")
        
        # Networking flow
        Users("Users") >> Nginx("Nginx")
        Nginx("Nginx") >> LoadBalancer("Azure LB")
        LoadBalancer("Azure LB") >> Kubernetes("K8s")
        
        # CI/CD Pipeline
        Cluster("CI/CD Pipeline"):
            Users("DevOps Team") >> Kafka("GitHub Actions (Events)")
            Kafka("GitHub Actions") >> Nginx("CI/CD Webhook")
            Nginx("CI/CD Webhook") >> Kubernetes("Deployments")
            
    # --- Microservices Layer ---
    Cluster("Backend Microservices (Flask/Gunicorn)"):
        Flask("auth-service", label="Authentication & RBAC", shape="database")
        Flask("account-service", label="Account Mgmt", shape="database")
        Flask("availability-service", label="Schedule Mgmt", shape="database")
        Flask("schedule-athlete-test", label="Test Orchestration", shape="database")
        Flask("view-test-results", label="Results API", shape="database")
        
        # Service Logic
        Flask("auth-service", label="Auth Logic")
        Flask("account-service", label="Account Logic")
        Flask("availability-service", label="Avail Logic")
        Flask("schedule-athlete-test", label="Schedule Logic")
        Flask("view-test-results", label="Results Logic")
        
        # Internal Communication
        Flask("schedule-athlete-test", label="Orchestrator")
        Flask("auth-service", label="Auth Client")
        Flask("availability-service", label="Avail Client")
        Flask("view-test-results", label="Results Client")
        
        # Service Connections
        Flask("auth-service", label="Auth Logic") >> Flask("account-service", label="Account Logic")
        Flask("auth-service", label="Auth Logic") >> Flask("availability-service", label="Avail Logic")
        Flask("schedule-athlete-test", label="Schedule Logic") >> Flask("auth-service", label="Auth Logic")
        Flask("schedule-athlete-test", label="Schedule Logic") >> Flask("availability-service", label="Avail Logic")
        Flask("schedule-athlete-test", label="Schedule Logic") >> Flask("view-test-results", label="Results Logic")
        
    # --- Data Layer (DynamoDB) ---
    Cluster("DynamoDB Persistence (Sharded Tables)"):
        DynamoDB("UserProfile", shape="database")
        DynamoDB("Auth", shape="database")
        DynamoDB("AthleteAvailability", shape="database")
        DynamoDB("AthleteTest", shape="database")
        DynamoDB("CountryAdo (GSI Map)", shape="database")
        
        # Service to DB connections
        Flask("account-service", label="Account Logic") >> DynamoDB("UserProfile", shape="database")
        Flask("auth-service", label="Auth Logic") >> DynamoDB("Auth", shape="database")
        Flask("availability-service", label="Avail Logic") >> DynamoDB("AthleteAvailability", shape="database")
        Flask("schedule-athlete-test", label="Schedule Logic") >> DynamoDB("AthleteAvailability", shape="database")
        Flask("schedule-athlete-test", label="Schedule Logic") >> DynamoDB("AthleteTest", shape="database")
        Flask("view-test-results", label="Results Logic") >> DynamoDB("AthleteTest", shape="database")
        
    # --- Frontend Layer ---
    Cluster("Frontend Application"):
        React("React SPA (MUI)", shape="server")
        Nginx("Nginx (Static Build)", shape="server")
        
        # Frontend Deployment
        Nginx("Nginx (Static Build)") >> LoadBalancer("Azure LB")
        React("React SPA (MUI)") >> Nginx("Nginx (Static Build)")
        
        # Frontend to Backend
        Nginx("Nginx (Proxy)") >> Flask("auth-service", label="Auth Logic")
        Nginx("Nginx (Proxy)") >> Flask("schedule-athlete-test", label="Schedule Logic")
        Nginx("Nginx (Proxy)") >> Flask("view-test-results", label="Results Logic")
        
    # --- Security & Config ---
    Cluster("Security & Configuration"):
        SecretsManager("K8s Secrets (AWS Creds)", shape="database")
        
        # Injection
        Kubernetes("K8s") >> SecretsManager("K8s Secrets")
        Kubernetes("K8s") >> Flask("auth-service", label="Auth Logic")
        Kubernetes("K8s") >> Flask("account-service", label="Account Logic")
        Kubernetes("K8s") >> Flask("availability-service", label="Avail Logic")
        Kubernetes("K8s") >> Flask("schedule-athlete-test", label="Schedule Logic")
        Kubernetes("K8s") >> Flask("view-test-results", label="Results Logic")
        
    # --- AWS Cloud ---
    Cluster("AWS Cloud"):
        AWS("DynamoDB Region") >> DynamoDB("UserProfile", shape="database")
        AWS("DynamoDB Region") >> DynamoDB("Auth", shape="database")
        AWS("DynamoDB Region") >> DynamoDB("AthleteAvailability", shape="database")
        AWS("DynamoDB Region") >> DynamoDB("AthleteTest", shape="database")
        AWS("DynamoDB Region") >> DynamoDB("CountryAdo (GSI Map)", shape="database")