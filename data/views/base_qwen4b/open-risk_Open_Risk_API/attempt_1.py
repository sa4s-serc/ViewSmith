from diagrams import Cluster, Cloud, Node, Shape
from diagrams.aws.security import IAM
from diagrams.onprem.database import MongoDB
from diagrams.onprem.queue import RabbitMQ
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.programming.framework import Flask
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.language import Cython

# Define the main clusters based on the architecture summary
data_layer = Cluster("Data Layer", 0.5)
computation_layer = Cluster("Computation Layer", 1.0)
api_gateway = Cluster("API Gateway", 2.0)
semantic_layer = Cluster("Semantic Layer", 3.0)
client_layer = Cluster("Client Layer", 4.0)
external_simulation = Cluster("External Simulation (Future)", 5.0)

# Define nodes
# Data Layer: MongoDB, RDF Metadata, EVE Data Server
data_mongodb = Shape("Database", "MongoDB", color="blue", label="MongoDB", fill_color="lightblue")
data_rdf = Shape("Document", "model_list.rdf", color="green", label="RDF Metadata Catalog", fill_color="lightgreen")
data_eve = Shape("Web Server", "Flask + EVE", color="orange", label="Data Server (Flask/EVE)", fill_color="lightyellow")

# Computation Layer: Library, Model Class
comp_lib = Shape("Library", "concentration_library.py", color="purple", label="Concentration Library (NumPy/Cython)", fill_color="lightpink")
comp_model = Shape("Class", "model.py", color="blue", label="Index Class (Template Method)", fill_color="lightblue")
comp_bootstrap = Shape("Process", "Bootstrap Resampling", color="red", label="Confidence Interval Est", fill_color="lightcoral")

# API Gateway: Model Server
api_server = Shape("Web Server", "model_server", color="orange", label="Model Server (Flask)", fill_color="lightyellow")
api_routes = Shape("Text", "Routes", color="black", label="/{model_name}", fill_color="white")

# Semantic Layer: RDF files
sem_gini = Shape("Document", "Gini_Index.rdf", color="green", label="Gini Index Metadata", fill_color="lightgreen")
sem_hhi = Shape("Document", "HHI_Index.rdf", color="green", label="HHI Index Metadata", fill_color="lightgreen")
sem_shannon = Shape("Document", "Shannon_Index.rdf", color="green", label="Shannon Index Metadata", fill_color="lightgreen")

# Client Layer: Explorers, Macros
cli_client = Shape("Application", "explorer.py", color="purple", label="CLI Explorer", fill_color="lightpink")
legacy_client = Shape("Application", "libreoffice_macros.py", color="purple", label="LibreOffice Macro", fill_color="lightpink")

# External Simulation (Partial)
ext_sim = Shape("Library", "C++ Simulation Engine", color="gray", label="C++ Simulation Engine", fill_color="lightgray")

# Draw connections
# Data Layer Connections
data_mongodb >> data_eve
data_rdf >> data_eve

# Computation Layer Connections
comp_lib >> comp_model
comp_model >> comp_bootstrap

# API Gateway Connections
api_server >> api_routes
api_server >> comp_model  # Calls computation via library
data_eve >> api_server    # Fetches data from Data Server

# Semantic Layer Connections
sem_gini >> api_server
sem_hhi >> api_server
sem_shannon >> api_server
data_rdf >> sem_gini  # RDF files defined in catalog

# Client Layer Connections
cli_client >> api_server
legacy_client >> api_server

# External Simulation (Future)
comp_model >> ext_sim

# Render the diagram
data_layer.add(data_mongodb, data_rdf, data_eve)
computation_layer.add(comp_lib, comp_model, comp_bootstrap)
api_gateway.add(api_server, api_routes)
semantic_layer.add(sem_gini, sem_hhi, sem_shannon)
client_layer.add(cli_client, legacy_client)
external_simulation.add(ext_sim)

print(data_layer + computation_layer + api_gateway + semantic_layer + client_layer + external_simulation)