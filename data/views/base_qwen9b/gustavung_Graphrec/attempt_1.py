from diagrams import Diagram, Cluster
from diagrams.programming.language import Python, Java
from diagrams.programming.framework import Flask, Android
from diagrams.onprem.server import Server
from diagrams.onprem.network import Http, Multipart
from diagrams.programming.web import Tensorflow
from diagrams.programming.other import AsyncTask
from diagrams.onprem.storage import File
from diagrams.generic.os import AndroidOS

with Diagram("Graphrec Client-Server Architecture", show=False):
    with Cluster("Android Client (Legacy)":
        MainActivity = Python("MainActivity")
        CameraActivity = Java("CameraActivity", "Android.hardware.Camera (Deprecated)")
        SurfaceOverlay = Java("SurfaceOverlay")
        ResultActivity = Java("ResultActivity")
        ImageUploadTask = AsyncTask("ImageUploadTask", "OkHttp Client")
        
        MainActivity >> CameraActivity
        CameraActivity >> SurfaceOverlay
        CameraActivity >> ResultActivity
        MainActivity >> ImageUploadTask
        ImageUploadTask >> Server
    )
    
    with Cluster("Python Backend (Flask TF 1.x)":
        FlaskServer = Flask("Flask Server", "/upload, /upload_stream")
        CnModel = Tensorflow("cn.py", "CNN Model", "TF 1.x Session")
        DataPipeline = Python("graph_images.py", "Data Pipeline")
        DataGen = Python("generate_data.py", "Synthetic Data Gen")
        
        FlaskServer >> CnModel
        FlaskServer >> DataPipeline
        DataPipeline >> DataGen
    )
    
    MainActivity >> ImageUploadTask
    ImageUploadTask >> Http("Multipart Request") >> FlaskServer
    FlaskServer >> ResultActivity
    DataGen >> FlaskServer