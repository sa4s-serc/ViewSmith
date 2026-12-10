from diagrams import Cluster, Diagram
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.network import ELB, Route53
from diagrams.aws.storage import S3
from diagrams.azure.compute import VM
from diagrams.gcp.compute import GCE, GKE
from diagrams.oci.compute import VirtualMachine as OCI_VM
from diagrams.alibabacloud.compute import ECS as AliCloudECS
from diagrams.digitalocean.compute import Droplet
from diagrams.programming.language import Go
from diagrams.onprem.iac import Terraform
from diagrams.onprem.iac import Ansible
from diagrams.onprem.database import Cassandra
from diagrams.onprem.monitoring import Prometheus
from diagrams.k8s.controlplane import APIServer
from diagrams.k8s.compute import Deployment, StatefulSet, DaemonSet
from diagrams.k8s.storage import PersistentVolumeClaim
from diagrams.k8s.network import Service
from diagrams.programming.framework import Flask, FastAPI
from diagrams.programming.flowchart import StartEnd, Process, ManualInput

with Diagram("leopardslab_gocloud: Cloud Abstraction Layer", show=False):
    
    # User/Developer Layer
    user = StartEnd("Developer/Application")
    go_code = Process("Go Application")
    flask_app = Flask("Flask/FastAPI App")
    
    # Infrastructure as Code & Provisioning
    with Cluster("IaC & Orchestration"):
        terraform = Terraform("Terraform")
        ansible = Ansible("Ansible")
        
    # Core Abstraction Library (The Facade)
    with Cluster("gocloud Core (Facade Pattern)"):
        core_lib = Process("gocloud.go (Facade)")
        factory = Process("CloudProvider Factory")
        strategy = Process("Auth/Signing Strategy")
        
        # Interfaces defined
        compute_iface = Process("Compute Interface")
        storage_iface = Process("Storage Interface")
        dns_iface = Process("DNS Interface")
        container_iface = Process("Container Interface")
        
        # Internal Data Handling (Trade-off: map[string]interface{})
        dynamic_data = Process("map[string]interface{}")
        
        # Builder Pattern Implementation
        builder = Process("Request Builder")
        
    # Provider Implementations (Strategy & Adapter Patterns)
    with Cluster("Provider Implementations (Strategy/Adapter)"):
        # AWS
        aws_provider = EC2("AWS Provider")
        aws_auth = Process("AWS SigV4/V2 Auth")
        
        # Google
        gcp_provider = GCE("GCP Provider")
        gcp_auth = Process("GCP OAuth2/JWT Auth")
        
        # Alibaba
        ali_provider = AliCloudECS("AliCloud Provider")
        ali_auth = Process("AliCloud HMAC Auth")
        
        # DigitalOcean
        do_provider = Droplet("DigitalOcean Provider")
        
        # Vultr
        vultr_provider = EC2("Vultr Provider")
        
        # OpenStack/Rackspace (Stub/Partial)
        openstack_provider = Process("OpenStack/Rackspace (Stub)")
        
    # Standardized Responses & Parsers
    parsers = Cluster("Response Normalization & Parsing")
    resp_parser = Process("Response Parser (resp.go)")
    
    # Infrastructure Targets (Where the abstraction points to)
    with Cluster("Target Cloud Infrastructure"):
        aws_infra = EC2("AWS EC2/Volumes")
        gcp_infra = GCE("GCP Compute")
        gke_infra = GKE("GKE Clusters")
        oci_infra = OCI_VM("OCI VM")
        ali_infra = AliCloudECS("AliCloud ECS")
        do_infra = Droplet("DO Droplets")
        
    # Monitoring & Observability
    monitoring = Cluster("Monitoring & Observability")
    prometheus = Prometheus("Prometheus")
    logs = Process("Centralized Logs")
    
    # High-level connections
    user -> go_code
    go_code -> flask_app
    flask_app -> terraform
    
    terraform -> core_lib
    ansible -> core_lib
    
    core_lib -> factory
    factory -> [aws_provider, gcp_provider, ali_provider, do_provider, vultr_provider, openstack_provider]
    
    core_lib -> strategy
    strategy -> [aws_auth, gcp_auth, ali_auth]
    
    core_lib -> compute_iface
    core_lib -> storage_iface
    core_lib -> dns_iface
    core_lib -> container_iface
    
    # Internal wiring of the core library
    compute_iface -> dynamic_data
    storage_iface -> dynamic_data
    dynamic_data -> builder
    builder -> [aws_provider, gcp_provider, ali_provider]
    
    # Adapter/Response flow
    [aws_provider, gcp_provider, ali_provider] -> resp_parser
    resp_parser -> dynamic_data
    
    # Output flow
    dynamic_data -> flask_app
    
    # Infrastructure to Monitoring
    [aws_infra, gcp_infra, oci_infra] -> prometheus
    [aws_infra, gcp_infra, oci_infra] -> logs
    
    # Kubernetes Representation (for GKE/EKS/ACK)
    with Cluster("Container Orchestration (Kubernetes)"):
        k8s_api = APIServer("K8s API Server")
        k8s_deploy = Deployment("App Deployment")
        k8s_svc = Service("K8s Service")
        k8s_pv = PersistentVolumeClaim("Persistent Volume")
        k8s_daemon = DaemonSet("Daemon Set")
        
        gke_infra -> k8s_api
        k8s_api -> k8s_deploy
        k8s_deploy -> k8s_svc
        k8s_pv -> gke_infra
        k8s_daemon -> k8s_api

    # Styling for clarity
    user = user.__class__(user, fillcolor="lightblue", fontcolor="black")
    go_code = go_code.__class__(go_code, fillcolor="lightyellow", fontcolor="black")
    core_lib = core_lib.__class__(core_lib, fillcolor="lightgreen", fontcolor="black", shape="trapezium")
    factory = factory.__class__(factory, fillcolor="lightgreen", fontcolor="black", shape="trapezium")
    strategy = strategy.__class__(strategy, fillcolor="lightgreen", fontcolor="black", shape="trapezium")
    builder = builder.__class__(builder, fillcolor="lightgreen", fontcolor="black", shape="trapezium")
    
    aws_provider = aws_provider.__class__(aws_provider, fillcolor="lightpink", fontcolor="black")
    gcp_provider = gcp_provider.__class__(gcp_provider, fillcolor="lightpink", fontcolor="black")
    ali_provider = ali_provider.__class__(ali_provider, fillcolor="lightpink", fontcolor="black")
    
    prometheus = prometheus.__class__(prometheus, fillcolor="lightgoldenrod", fontcolor="black")