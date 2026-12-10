from diagrams import Diagram, Cluster
from diagrams.onprem.server import Server
from diagrams.onprem.database import Database
from diagrams.onprem.network import Internet, DNS, LoadBalancer, VPC
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI
from diagrams.aws.compute import Lambda
from diagrams.aws.database import DynamoDB
from diagrams.gcp.ml import SpeechToText
from diagrams.gcp.storage import CloudStorage
from diagrams.onprem.cloud import Container
from diagrams.onprem.security import Firewall
from diagrams.onprem.monitoring import Prometheus

with Diagram("Warehouse Robot: Hybrid Sim-to-Real Architecture", show=False, direction="TB"):

    # --- Layer 1: Physical & Digital Assets ---
    with Cluster("Layer 1: Physical & Digital Assets (Source of Truth)"):
        stl_files = Server("STL Library", shape="folder")
        stl_files += "UpperArm.STL"
        stl_files += "Forearm.STL"
        stl_files += "Wristcap.STL"
        stl_files += "Base.STL"
        stl_files += "Basket.STL"
        
        # Connection to simulation
        stl_files >> Python("Asset Loader")

    # --- Layer 2: Logic & Simulation (The Brain) ---
    with Cluster("Layer 2: Logic & Simulation (The Brain)"):
        # CoppeliaSim Control Core
        with Cluster("CoppeliaSim (Control Core)"):
            sim_server = Server("CoppeliaSim Engine")
            sim_server += Python("sim.py", "Physics Loop")
            sim_server += Python("robot.py", "Robot Abstraction")
            sim_server += Python("main.py", "Orchestrator")
            sim_server += Python("simConst.py", "Params")
            
            # Math Core
            math_core = Server("Jupyter Notebook", shape="file")
            math_core += "cinematica_inversa.ipynb"
            
            # Visual targets in sim
            sim_server += "PlanetClusterH40.STL (Target)"

        # Unity Visualization Core
        with Cluster("Unity (Visualization Core)"):
            unity_pkg = Server(".unitypackage")
            unity_pkg += "warehouse_simulation_export"
            unity_pkg += "VR/AR Interface"
            unity_pkg += "Logistics Flow"

        # Inter-sim communication
        sim_server << unity_pkg
        sim_server >> math_core

    # --- Layer 3: Interaction & Data (The Nervous System) ---
    with Cluster("Layer 3: Interaction & Data (Nervous System)"):
        # Perception & Vision
        with Cluster("Perception & Computer Vision (Edge)"):
            camera = Server("Onboard Camera")
            camera += Python("OCR use.py", "OCR Pipeline")
            camera += Python("LabelingRegions.py", "ROI Def")
            camera += Python("OCR_Lite.py", "Fast OCR")
            camera += Python("LettersNumbersClassification.py", "ML Model")
            
            camera >> sim_server

        # Human Machine Interaction
        with Cluster("Human-Machine Interaction (HMI)"):
            voice_input = Server("Microphone")
            voice_input += "Voice Commands"
            
            web_dash = Server("Web Dashboard", shape="monitor")
            web_dash += "index.html"
            web_dash += "Observer Pattern"

        # Cloud Infrastructure
        with Cluster("Cloud Backend (Google Cloud)"):
            cloud_speech = Lambda("Speech-to-Text Function")
            cloud_db = Database("Firebase Realtime DB")
            cloud_storage = CloudStorage("Cloud Storage")
            
            cloud_speech += "Process Audio"
            cloud_db += "Telemetry"
            cloud_db += "Task Queues"
            cloud_db += "Inventory"

        # Cloud Connection
        voice_input >> cloud_speech
        cloud_speech >> sim_server
        
        # Data Sync
        sim_server >> cloud_db
        cloud_db >> web_dash
        camera >> cloud_storage # Backup logs

    # --- External Networks & Users ---
    with Cluster("External Environment"):
        user = Server("Operator")
        internet = Internet("Internet")
        
        # Firewall protecting the edge
        fw = Firewall("Edge Firewall")
        
        # DNS resolution
        dns = DNS("DNS")

    # --- Traffic Flow ---
    user >> voice_input
    user >> web_dash
    internet >> cloud_speech
    internet >> cloud_db
    
    # Edge to Cloud
    sim_server >> internet
    cloud_db >> internet
    
    # Feedback Loop
    web_dash >> sim_server

# Styling
sim_server["color", "lightblue", "fontname", "Courier"]
cloud_db["color", "lightgreen", "fontname", "Courier"]
cloud_speech["color", "lightyellow", "fontname", "Courier"]
stl_files["color", "lightgray", "fontname", "Courier"]