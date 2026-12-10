from diagrams import Diagram, Cluster, User
from diagrams.programming.mobile import Android
from diagrams.programming.web import Flask, PythonCode
from diagrams.onprem.machine_learning import Tensorflow
from diagrams.onprem.network import Http, Multipart
from diagrams.programming.other import AsyncTask
from diagrams.onprem.storage import File
from diagrams.onprem.data import DataPipeline
from diagrams.programming.flowchart import StartEnd, Process, DataStore
from diagrams.onprem.database import Database

with Diagram("Graphrec Architecture: Client-Server Legacy Prototype", show=False, direction="TB"):
    
    # --- User/Client Section ---
    with Cluster("Client Side (Android Legacy)", "Thin UI Wrapper"):
        UserActor = User("User")
        MainActivity = Android("MainActivity.java", "Entry Point")
        CameraActivity = Android("CameraActivity.java", "Legacy Camera API")
        SurfaceOverlay = Android("SurfaceOverlay.java", "Red Crop Frame")
        ResultActivity = Android("ResultActivity.java", "Feedback UI")
        ImageUploadTask = AsyncTask("ImageUploadTask.java", "OkHttp / AsyncTask")
        
        UserActor >> MainActivity
        MainActivity >> CameraActivity
        CameraActivity >> SurfaceOverlay
        CameraActivity >> ResultActivity
        MainActivity >> ImageUploadTask
        
        # Local Data Storage
        TempImageFile = File("temp_image.jpg", "Local Storage")
        CameraActivity >> TempImageFile
        
    # --- Communication Layer ---
    with Cluster("Network Interface", "Local Network (192.168.0.114:5000)"):
        NetworkChannel = Http("OkHttp Client", "Multipart Body")
        ImageUploadTask >> NetworkChannel
        
    # --- Server Side Section ---
    with Cluster("Server Side (Python Backend)", "TF 1.x / Flask"):
        FlaskServer = Flask("server.py", "/upload Endpoint")
        
        # Model Logic
        CnModel = Tensorflow("cn.py", "CNN Model", "Conv Layers + FC")
        FlaskServer >> CnModel
        
        # Data Logic
        DataPipeline = PythonCode("graph_images.py", "Data Pipeline", "Resize/Feed")
        DataGen = PythonCode("generate_data.py", "Data Generator", "Procedural Linear")
        
        DataPipeline >> DataGen
        DataGen >> DataStore("Synthetic Dataset", "PNG Images")
        DataPipeline >> DataStore("Synthetic Dataset", "PNG Images")
        
        # Connections for Inference
        FlaskServer >> DataPipeline
        DataPipeline >> CnModel
    )
    
    # --- Data Flow Connections ---
    NetworkChannel >> FlaskServer
    
    # Feedback Loop
    FlaskServer >> ResultActivity
    
    # Cross-Reference: Data Gen feeds the same dataset used by Pipeline
    DataGen >> FlaskServer