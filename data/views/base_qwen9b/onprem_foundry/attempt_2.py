from diagrams import Diagram, User, Cloud
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.vcs import Git
from diagrams.onprem.database import Postgresql
from diagrams.onprem.network import Nginx
from diagrams.generic.server import Server
from diagrams.generic.network import Network
from diagrams.k8s.controlplane import KubeProxy
from diagrams.k8s.compute import Deployment, Pod
from diagrams.box import Box
from diagrams.programming.language import Go

# Define the main diagram
with Diagram("Foundry: Furnace Microservice Architecture", show=False, ratio=1.3):
    
    # ============ External Actors ============
    Client = User("Client", shape="figure")
    CI_CD = User("CI / CD Pipeline", shape="user")
    
    # ============ Infrastructure Layer ============
    Internet = Cloud("Internet")
    LB = Nginx("External Load Balancer", shape="loadbalancer")
    LB << Label("Port 10201 (gRPC)")
    
    K8s_Cluster = Container("Kubernetes Cluster", shape="folder")
    K8s_Cluster << Label("On-Premise")
    
    # ============ Core Service: Furnace ============
    Furnace_Deployment = Deployment("Furnace Service", Go("furnace"))
    Furnace_Deployment << Label("Stateless Worker")
    
    # Internal logical components of the service
    with Furnace_Deployment:
        API_Gateway = Server("gRPC API", shape="box")
        Queue_Manager = Server("Queue Manager", shape="box")
        Scheduler = Server("Worker Pool Scheduler", shape="box")
        Builder = Server("Builder Strategy", shape="box")
        State_Manager = Server("State Repository", shape="box")
        
        # Internal connections
        API_Gateway >> Queue_Manager
        Queue_Manager >> Scheduler
        Scheduler >> Builder
        Builder >> State_Manager
        API_Gateway == State_Manager # State sync for consistency

    # ============ Data Stores & External Systems ============
    Build_Status_DB = Postgresql("Build Status DB", shape="database")
    Build_Status_DB << Label("Persistence")
    
    AUR_Mirror = Server("AUR Metadata Cache", shape="box", label="Local FS")
    Git_Repo = Git("AUR Git Repo (Source)", shape="git")
    Metrics_Server = Prometheus("Prometheus", shape="monitoring")
    
    # ============ Resource Management ============
    Resource_Limit = Server("Resource Limits (CPU/RAM)", shape="box", label="Env Vars")

    # ============ Connections & Data Flow ============
    
    # 1. Client Traffic
    Client >> Internet
    Internet >> LB
    LB >> Furnace_Deployment
    
    # 2. Internal Service Flow (gRPC)
    Furnace_Deployment >> API_Gateway
    API_Gateway >> Queue_Manager
    
    # 3. Build Execution Flow
    Scheduler >> Builder
    Builder >> Git_Repo
    Builder >> AUR_Mirror
    Builder >> Resource_Limit
    
    # 4. State Management
    State_Manager >> Build_Status_DB
    Queue_Manager >> Build_Status_DB
    
    # 5. Observability
    Furnace_Deployment == Metrics_Server
    
    # 6. CI/CD Integration (for deployment)
    CI_CD >> LB

# Styling
Furnace_Deployment << Label("Core Microservice")
LB << Label("Entry Point")
Metrics_Server << Label("Observability")
Build_Status_DB << Label("Persistence")

# Use arrows for dependencies and edges for interactions
# The default diagram library uses edges for all connections, which is appropriate here.
# Explicitly styling the critical path.
Client >> LB: style="bold"
LB >> Furnace_Deployment: style="solid"
Scheduler >> Builder: style="dashed"
Builder >> Git_Repo: style="dashed"