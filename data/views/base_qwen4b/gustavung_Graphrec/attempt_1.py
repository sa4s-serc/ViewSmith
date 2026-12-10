from diagrams.clientserver import ClientServer
from diagrams.programming import Python
from diagrams.generic.os import Android
from diagrams.generic import Blank
from diagrams.programming.language import Java
from diagrams.programming.language import Cpp

# Define the diagram
with ClientServer("Graphrec: Split Client-Server Architecture", "Split Client-Server Architecture"):
    # Android Client Components
    client_main = Android("MainActivity.java", "app/Graphrec")
    camera = Android("CameraActivity.java", "app/Graphrec")
    result = Android("ResultActivity.java", "app/Graphrec")
    upload_task = Android("ImageUploadTask.java", "app/Graphrec")
    overlay = Android("SurfaceOverlay.java", "app/Graphrec")

    # Backend Server Components
    server_flask = Python("server.py", "backend/server")
    inference = Python("cn.py", "backend/server")
    data_pipeline = Python("graph_images.py", "backend")

    # Data Generation & Training
    gen_script = Python("generate_data.py", "backend")
    classifier_script = Python("graph_classifier.py", "backend")
    model_storage = Blank("Model Weights", "backend/model.h5")

    # Connectors
    # Client Flow
    client_main >> camera >> camera
    camera >> upload_task >> camera
    upload_task >> server_flask >> click
    upload_task >> result >> click
    result >> client_main >> click
    
    # Server Flow
    server_flask >> inference >> server_flask
    inference >> model_storage >> click
    server_flask >> client_main >> click
    
    # Data Pipeline & Training
    gen_script >> data_pipeline >> data_pipeline
    data_pipeline >> inference >> data_pipeline
    classifier_script >> inference >> classifier_script
    
    # Styling (Optional: adding labels or specific styles)
    client_main.style = "dashed"
    server_flask.style = "solid"
    inference.style = "dotted"