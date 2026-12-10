from diagrams import Diagram, Cluster
from diagrams.programming.web import Tornado
from diagrams.onprem.web import Flask, Nginx
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.storage import LocalStack
from diagrams.programming.language import Python, JavaScript
from diagrams.programming.cloud import Kintone
from diagrams.onprem.network import Http
from diagrams.onprem.security import Firewall
from diagrams.programming.flowchart import StartEnd, Process, Decision, Document, Database
from diagrams.aws.compute import EC2

with Diagram("Karura: Machine Learning Platform Architecture", show_keys=True, direction="TB", ratio="auto", orientation="TD"):
    
    # Client Tier (Kintone Apps)
    with Cluster("Client Tier (Kintone Apps)", shape="bricks"):
        MasterApp = Kintone("Master App")
        ClientApp = Kintone("Client App")
        
        # UI Logic within Kintone
        with Cluster("Master App Logic", shape="cylinder"):
            MasterController = Python("karura.master.js")
            
        with Cluster("Client App Logic", shape="cylinder"):
            ClientPlugin = JavaScript("karura.client.js")
            
    # Communication Layer
    with Cluster("Communication Layer", shape="hexagon"):
        HttpProtocol = Http("JSON over HTTP")
        Firewall = Firewall("WAF/Security")
        
    # Server Tier (Core Engine)
    with Cluster("Server Tier (Python Backend)", shape="server"):
        ServerApp = Tornado("Tornado Web App")
        
        # Core Modules
        with Cluster("Core Engine Modules", shape="box"):
            ModelManager = Python("model_manager.py")
            FieldManager = Python("field_manager.py")
            Dataset = Python("dataset.py")
            FeatureBuilder = Python("feature_builder.py")
            ModelBuilder = Python("model_builder.py")
            
        # Persistence
        with Cluster("Persistent Store (Local)", shape="database"):
            ModelStore = LocalStack("store/ (Joblib Models)")
            MetaStore = PostgreSQL("Metadata (JSON)")
            
    # External Data Source
    with Cluster("Data Source", shape="cylinder"):
        KintoneDB = Kintone("Kintone Records")

    # --- Connections ---

    # Client to Server
    ClientApp >> ClientPlugin
    ClientPlugin >> HttpProtocol
    HttpProtocol -- Firewall --> ServerApp
    
    MasterApp >> MasterController
    MasterController >> HttpProtocol
    HttpProtocol -- Firewall --> ServerApp

    # Server Internal Logic
    ServerApp >> ModelManager
    ModelManager >> FieldManager
    FieldManager >> Dataset
    Dataset >> FeatureBuilder
    FeatureBuilder >> ModelBuilder
    ModelBuilder >> ModelStore
    ModelManager >> MetaStore
    
    # Prediction Flow
    ServerApp >> ModelStore
    ModelManager >> ModelStore
    ModelStore -- "Load Model" --> ModelBuilder
    
    # Data Ingestion
    KintoneDB >> MasterController
    MasterController >> KintoneDB
    
    # Labels
    MasterApp == "Configure & Train" == ClientApp
    ClientApp == "Predict" == ServerApp
    ModelManager == "Orchestrate Pipeline" == ModelBuilder