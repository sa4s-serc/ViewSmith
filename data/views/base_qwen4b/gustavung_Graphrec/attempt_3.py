from diagrams.clientserver import ClientServer
from diagrams.generic.os import Android
from diagrams.programming.language import Python
from diagrams.programming.framework import Flask
from diagrams.programming.language import Java
from diagrams.generic import Blank
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Decision

# Define the diagram
with ClientServer("Graphrec Architecture", "Client-Server with ML Training Pipeline"):
    # Android Client Components
    client_main = Android("MainActivity.java", "app/Graphrec")
    camera = Android("CameraActivity.java", "app/Graphrec")
    result = Android("ResultActivity.java", "app/Graphrec")
    upload_task = Android("ImageUploadTask.java", "app/Graphrec")
    overlay = Android("SurfaceOverlay.java", "app/Graphrec")

    # Backend Server Components
    server_flask = Flask("server.py", "backend/server")
    inference = Python("cn.py", "backend/server")
    data_pipeline = Python("graph_images.py", "backend")

    # Data Generation & Training
    gen_script = Python("generate_data.py", "backend")
    classifier_script = Python("graph_classifier.py", "backend")
    model_storage = Blank("Model Weights", "backend/model.h5")

    # Data Generation & Training Tools
    data_gen = InputOutput("PIL (Pillow)", "data_generation")

    # Connectors: Client Flow (Visual Recognition & Capture)
    client_main >> camera
    camera >> camera  # Preview loop
    camera >> upload_task
    upload_task >> server_flask
    server_flask >> result
    result >> client_main

    # Connectors: Server Flow (Inference)
    server_flask >> inference
    inference >> model_storage
    inference >> inference  # Batch processing loop

    # Connectors: Data Pipeline & Training
    gen_script >> data_pipeline
    data_pipeline >> inference
    classifier_script >> inference
    data_gen >> gen_script

    # Styling
    client_main.style = "dashed"
    camera.style = "double"
    result.style = "filled"
    upload_task.style = "dotted"
    server_flask.style = "double"
    inference.style = "dashed"
    model_storage.style = "filled"
    data_pipeline.style = "solid"
    gen_script.style = "solid"
    classifier_script.style = "solid"
    overlay.style = "dashed"