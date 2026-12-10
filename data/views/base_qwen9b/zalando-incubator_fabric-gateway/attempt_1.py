from diagrams import Diagram, Cluster
from diagrams.onprem.container import Kubernetes, Pod, Service
from diagrams.k8s.controlplane import API, APIServer
from diagrams.programming.framework import Scala
from diagrams.programming.language import Python, JavaScript
from diagrams.onprem.network import LoadBalancer, DNS
from diagrams.onprem.security import Firewall
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.web import Nginx
from diagrams.gis.server import Consul
from diagrams.onprem.iac import Helm
from diagrams.onprem.gitops import ArgoCD
from diagrams.onprem.vcs import GitHub
from diagrams.saas.identity import Okta
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.programming.runtime import Akka

with Diagram("Fabric Gateway - Kubernetes Operator Architecture", show=False, ratio="1.5, 1.5, 1.5, 1.5"):

    # --- External & User Context ---
    with Cluster("External Systems & Users"):
        User = Nginx("User / Client")
        IAM = Okta("Zalando IAM")
        StackSetController = Kubernetes("Zalando StackSet Controller")
        GitRepo = GitHub("Git Repository (CRDs)")
        FrontendDocs = JavaScript("Doc Site (React/RxJS)")

    # --- Ingress & Network Layer ---
    with Cluster("Ingress & Network Layer"):
        LoadBalancer = LoadBalancer("Service Load Balancer")
        DNS = DNS("DNS / Hostnames (v1/.example.com)")
        Firewall = Firewall("Network Security / TLS Enforcement")
        Skipper = Nginx("Skipper (Upstream Router)")

    # --- Control Plane (Operator Core) ---
    with Cluster("Control Plane: Fabric Gateway Operator"):
        Operator = Scala("Fabric Gateway Operator")
        
        with Cluster("Operator Internal Logic"):
            Validation = Python("Admission Webhook / Validator")
            Reconciler = Python("Metacontroller / Reconciler")
            DerivationChain = Scala("Ingress Derivation Chain")
            
            with Cluster("Derivation Pipeline Steps"):
                AuthCheck = Scala("Authentication (JWT)")
                AuthZCheck = Scala("Authorization (Privileges)")
                RateLimit = Scala("Rate Limiting")
                Whitelist = Scala("Service/Employee Whitelist")
                StackDiscovery = Scala("StackSet Discovery")
                FilterInject = Scala("Custom Filters Injection")

        with Cluster("Metacontroller Components"):
            MetaController = Kubernetes("Metacontroller (Composite Controller)")
            IngressGen = Kubernetes("Ingress Generator")

    # --- Infrastructure & Storage ---
    with Cluster("Infrastructure & Storage"):
        K8sCluster = Kubernetes("Kubernetes Cluster")
        Etcd = PostgreSQL("Etcd (State Store)")
        ConfigMaps = Python("ConfigMaps / Secrets")
        Monitoring = Prometheus("Prometheus")
        Logging = Grafana("Grafana / Logging")

    # --- Data Flow Connections ---
    
    # User to Frontend and API
    User >> FrontendDocs
    User >> LoadBalancer

    # DNS and Load Balancer
    DNS >> LoadBalancer
    LoadBalancer >> Firewall
    Firewall >> Skipper

    # Operator Admission Flow
    User >> Validation
    Validation >> Reconciler

    # Reconciler to Metacontroller
    Reconciler >> MetaController

    # Metacontroller to Kubernetes Resources
    MetaController >> IngressGen
    IngressGen >> K8sCluster

    # Skipper Communication
    Skipper >> K8sCluster

    # Operator Internal Flow
    Reconciler >> StackDiscovery >> StackSetController
    StackSetController >> DerivationChain
    DerivationChain >> AuthCheck >> AuthZCheck >> RateLimit >> Whitelist >> FilterInject
    FilterInject >> IngressGen

    # Infrastructure Dependencies
    Operator << Etcd
    Operator << ConfigMaps
    Operator >> Monitoring
    Operator >> Logging

    # GitOps / CI/CD
    GitRepo >> ArgoCD
    ArgoCD >> K8sCluster

    # Styling
    Operator = Operator.fill('black').stroke('white', width=2)
    DerivationChain = DerivationChain.fill('lightblue').stroke('blue', width=2)
    MetaController = MetaController.fill('lightgreen').stroke('green', width=2)
    Validation = Validation.fill('lightyellow').stroke('orange', width=2)
    User = User.fill('lightgray')
    Skipper = Skipper.fill('lightcyan')