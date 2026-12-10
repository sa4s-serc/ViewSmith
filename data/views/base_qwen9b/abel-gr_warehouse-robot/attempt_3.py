from diagrams import Diagram, Cluster
from diagrams.onprem.virtualization import VirtualMachine
from diagrams.onprem.database import Database
from diagrams.onprem.network import Internet, Firewall, DNS
from diagrams.programming.language import Python, Bash, Jupyter
from diagrams.onprem.workflow import Jupyter as JupyterNotebook
from diagrams.aws.compute import Lambda
from diagrams.gcp.ml import SpeechToText
from diagrams.gcp.storage import CloudStorage
from diagrams.onprem.cloud import Firebase
from diagrams.programming.framework import FastAPI
from diagrams.gcp.network import CDN
from diagrams.onprem.iac import Docker
from diagrams.onprem.container import Container
from diagrams.gis.server import Geoserver

with Diagram("Warehouse Robot: Hybrid Sim-to-Real Architecture", show=False, direction="TB"):

    # --- Layer 1: Physical & Digital Assets (The "Source of Truth") ---
    with Cluster("Layer 1: Physical & Digital Assets"):
        with Cluster("Mechanical Design (3D Assets)"):
            stl_library = Container("STL Library")
            stl_library += "UpperArm.STL"
            stl_library += "Forearm.STL"
            stl_library += "Wristcap.STL"
            stl_library += "Base.STL"
            stl_library += "Basket.STL"
            stl_library += "PlanetClusterH40.STL"
            
            # Connection to simulation
            stl_library >> Python("Asset Loader")

    # --- Layer 2: Logic & Simulation (The "Brain") ---
    with Cluster("Layer 2: Logic & Simulation"):
        # CoppeliaSim Control Core
        with Cluster("CoppeliaSim (Control Core)"):
            sim_vm = VirtualMachine("CoppeliaSim Host")
            sim_vm += Python("sim.py", "Physics Loop")
            sim_vm += Python("robot.py", "Robot Abstraction")
            sim_vm += Python("main.py", "Orchestrator")
            sim_vm += Python("simConst.py", "Params")
            
            # Math Core
            math_core = JupyterNotebook("Jupyter Notebook")
            math_core += "cinematica_inversa.ipynb"
            math_core >> sim_vm
            
            # Visual targets in sim
            sim_vm += "PlanetClusterH40.STL (Target)"

        # Unity Visualization Core
        with Cluster("Unity (Visualization Core)"):
            unity_pkg = Container("Unity Environment")
            unity_pkg += ".unitypackage"
            unity_pkg += "VR/AR Interface"
            unity_pkg += "Logistics Flow"

        # Inter-sim communication
        sim_vm << unity_pkg
        sim_vm >> math_core

    # --- Layer 3: Interaction & Data (The "Nervous System") ---
    with Cluster("Layer 3: Interaction & Data"):
        # Perception & Vision
        with Cluster("Perception & Computer Vision (Edge)"):
            camera = Container("Onboard Camera")
            camera += Python("OCR use.py", "OCR Pipeline")
            camera += Python("LabelingRegions.py", "ROI Def")
            camera += Python("OCR_Lite.py", "Fast OCR")
            camera += Python("LettersNumbersClassification.py", "ML Model")
            
            camera >> sim_vm

        # Human Machine Interaction
        with Cluster("Human-Machine Interaction (HMI)"):
            voice_input = Container("Microphone")
            voice_input += "Voice Commands"
            
            web_dash = FastAPI("Web Dashboard")
            web_dash += "index.html"
            web_dash += "Observer Pattern"

        # Cloud Infrastructure
        with Cluster("Cloud Backend (Google Cloud)"):
            cloud_speech = SpeechToText("Speech-to-Text Function")
            cloud_db = Firebase("Firebase Realtime DB")
            cloud_storage = CloudStorage("Cloud Storage")
            
            cloud_speech += "Process Audio"
            cloud_db += "Telemetry"
            cloud_db += "Task Queues"
            cloud_db += "Inventory"

        # Cloud Connection
        voice_input >> cloud_speech
        cloud_speech >> sim_vm
        
        # Data Sync
        sim_vm >> cloud_db
        cloud_db >> web_dash
        camera >> cloud_storage # Backup logs

    # --- External Networks & Users ---
    with Cluster("External Environment"):
        user = Container("Operator")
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
    sim_vm >> internet
    cloud_db >> internet
    
    # Feedback Loop
    web_dash >> sim_vm

# Styling
sim_vm["color", "lightblue", "fontname", "Courier"]
cloud_db["color", "lightgreen", "fontname", "Courier"]
cloud_speech["color", "lightyellow", "fontname", "Courier"]
stl_library["color", "lightgray", "fontname", "Courier"]
camera["color", "lime", "fontname", "Courier"]
web_dash["color", "orange", "fontname", "Courier"]