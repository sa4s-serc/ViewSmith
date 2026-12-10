from diagrams import Diagram, Cluster, Edge
from diagrams.onprem.client import Users
from diagrams.onprem.network import Nginx, LoadBalancer
from diagrams.onprem.cloud import AWS
from diagrams.onprem.database import DynamoDB
from diagrams.onprem.container import Kubernetes
from diagrams.programming.language import Python, React
from diagrams.programming.web import Flask
from diagrams.onprem.security import SecretsManager
from diagrams.onprem.queue import GitHubActions

with Diagram("Hotshot07: International Doping Testing System", show=False, direction="TB", scale=1.0):
    
    # --- Client Layer ---
    Cluster("Client Layer"):
        Users("Athletes, Testers, Orchestrators", shape="users")
    
    # --- Infrastructure & Orchestration ---
    Cluster("Kubernetes Orchestration"):
        LoadBalancer("Azure Load Balancer")
        Kubernetes("K8s Cluster")
        Nginx("Nginx (Reverse Proxy)")
        
        # External Access Flow
        Users("Users") >> Nginx("Nginx")
        Nginx("Nginx") >> LoadBalancer("Azure LB")
        LoadBalancer("Azure LB") >> Kubernetes("K8s Cluster")
    
    # --- CI/CD Pipeline ---
    Cluster("CI/CD & Deployment"):
        GitHubActions("GitHub Actions")
        SecretsManager("AWS Secrets (K8s)")
        
        # Pipeline Flow
        GitHubActions("Pipeline") >> Kubernetes("K8s Cluster")
        Kubernetes("K8s Cluster") >> SecretsManager("Inject Secrets")
    
    # --- Backend Microservices Layer ---
    Cluster("Microservices (Flask/Gunicorn)"):
        Flask("auth-service", label="Auth & RBAC")
        Flask("account-service", label="Account Mgmt")
        Flask("availability-service", label="Scheduling")
        Flask("schedule-athlete-test", label="Test Orchestration")
        Flask("view-test-results", label="Results API")
        
        # Service-to-Service Communication
        Flask("schedule-athlete-test") >> Flask("auth-service")
        Flask("schedule-athlete-test") >> Flask("availability-service")
        Flask("schedule-athlete-test") >> Flask("view-test-results")
        Flask("view-test-results") >> Flask("auth-service")
        Flask("account-service") >> Flask("auth-service")
        
        # Shared Logic (Implicit via GSI/Transactions)
        Flask("auth-service") --> "Shared GSI Logic"
        Flask("availability-service") --> "Shared GSI Logic"
    
    # --- Data Persistence Layer (DynamoDB) ---
    Cluster("DynamoDB Data Layer (Sharded)"):
        DynamoDB("UserProfile", label="Users & Metadata")
        DynamoDB("Auth", label="Credentials & Tokens")
        DynamoDB("AthleteAvailability", label="Time Slots")
        DynamoDB("AthleteTest", label="Test Records & Results")
        DynamoDB("CountryAdo", label="Country ID Map")
        
        # Service to Database Connections
        Flask("auth-service") >> DynamoDB("Auth")
        Flask("account-service") >> DynamoDB("UserProfile")
        Flask("availability-service") >> DynamoDB("AthleteAvailability")
        Flask("schedule-athlete-test") >> DynamoDB("AthleteAvailability")
        Flask("schedule-athlete-test") >> DynamoDB("AthleteTest")
        Flask("view-test-results") >> DynamoDB("AthleteTest")
    
    # --- Frontend Layer ---
    Cluster("Frontend Application"):
        React("React SPA (MUI)")
        
        # Frontend Deployment
        Nginx("Static Build Nginx") >> LoadBalancer("Azure LB")
        React("App") >> Nginx("Static Build Nginx")
        
        # Frontend to Backend
        Nginx("Reverse Proxy") >> Flask("auth-service")
        Nginx("Reverse Proxy") >> Flask("schedule-athlete-test")
        Nginx("Reverse Proxy") >> Flask("view-test-results")
        Nginx("Reverse Proxy") >> Flask("account-service")
    
    # --- AWS Cloud Context ---
    Cluster("AWS Cloud Environment"):
        AWS("DynamoDB Region")
        
        # Cloud to Data Connection
        DynamoDB("UserProfile") --> AWS("DynamoDB Region")
        DynamoDB("Auth") --> AWS("DynamoDB Region")
        DynamoDB("AthleteAvailability") --> AWS("DynamoDB Region")
        DynamoDB("AthleteTest") --> AWS("DynamoDB Region")
        DynamoDB("CountryAdo") --> AWS("DynamoDB Region")

    # --- Styling & Layout Adjustments ---
    # Adjust spacing for clarity
    Nginx("Reverse Proxy").parent = Kubernetes("K8s Cluster")
    React("App").parent = Nginx("Static Build Nginx")