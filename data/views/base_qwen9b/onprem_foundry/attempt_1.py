from diagrams import Container, Diagram, User, Cloud
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.database import Postgresql
from diagrams.onprem.vcs import Git
from diagrams.onprem.queue import Kafka
from diagrams.k8s.controlplane import KubeProxy
from diagrams.k8s.compute import Deployment
from diagrams.programming.language import Go
from diagrams.generic.server import Server
from diagrams.box import Box
from diagrams import Label

# Define the main diagram style
with Diagram("Foundry: Furnace Microservice Architecture", show=False, ratio=1.2):
    # External Actors
    Client = User("Client", shape="figure")
    
    # Infrastructure Layer (Kubernetes)
    K8s_Cluster = Container("Kubernetes Cluster", shape="folder")
    KubeProxy = KubeProxy("Gateway / Load Balancer", shape="loadbalancer")
    
    # Core Microservice: Furnace
    Furnace_Service = Deployment("Furnace Service", Go("furnace"))
    Furnace_Service << Server("gRPC Server:10201", "HTTP Server:10200")
    
    # Internal Components of Furnace (Logical/Abstract representation inside the service box)
    with K8s_Cluster:
        # The service itself
        Furnace_Instance = Deployment("Furnace Worker Pool", Go("furnace"))
        Furnace_Instance << Server("Worker Pool (Goroutines)")
        
        # Internal dependencies represented as smaller nodes connected to the main service
        State_Manager = Server("State Manager (pkgMap)", shape="box")
        Scheduler = Server("Scheduler", shape="box")
        Builder_Interface = Server("Builder Interface (MakepkgBuilder)", shape="box")
        Metrics_Wrapper = Server("Metrics Wrapper", shape="box")
        
        # Connect internal components to the main worker pool
        Furnace_Instance >> State_Manager
        Furnace_Instance >> Scheduler
        Furnace_Instance >> Builder_Interface
        Builder_Interface >> Metrics_Wrapper
        
        # Data Stores
        AUR_Mirror = Server("AUR Metadata Cache", shape="database", label="Local FS/Cache")
        Build_Queue_DB = Postgresql("Build Status DB", shape="database")
        
        # Observability
        Monitoring = Prometheus("Prometheus", shape="monitoring")
        
        # External Dependencies
        Git_Server = Git("AUR Git Repository (Source)", shape="git")
        Load_Balancer = Cloud("External Load Balancer", shape="cloud")

    # Connectors and Relationships
    
    # 1. Client Communication
    # The client hits the Gateway, which routes to the Furnace Service
    Client >> KubeProxy
    KubeProxy >> Furnace_Service
    
    # 2. Internal Data Flow (Build Request)
    # The Furnace Service (acting as the API) talks to the internal Worker Pool
    Furnace_Service >> Furnace_Instance
    Furnace_Instance >> Build_Queue_DB
    
    # 3. Build Execution Flow
    # Worker Pool fetches source code
    Furnace_Instance >> Git_Server
    # Worker Pool executes build logic
    Furnace_Instance >> Builder_Interface
    
    # 4. Observability
    # Metrics are pushed to Prometheus
    Furnace_Instance == Monitoring
    Furnace_Service == Monitoring
    
    # 5. State Management
    # State manager updates the DB
    State_Manager == Build_Queue_DB
    
    # 6. Styling for clarity
    Furnace_Service << Label("Core API")
    Furnace_Instance << Label("Execution Engine")
    KubeProxy << Label("Entry Point")
    Monitoring << Label("Observability")
    Build_Queue_DB << Label("Persistence")
    
    # Configure line styles
    Client >> KubeProxy: style="bold"
    KubeProxy >> Furnace_Service: style="solid"
    Furnace_Service >> Furnace_Instance: style="dashed"
    Furnace_Instance >> Git_Server: style="dashed"
    Furnace_Instance >> Builder_Interface: style="solid"
    Furnace_Instance == Monitoring: style="dashed,dotted"