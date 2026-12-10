from diagrams import Cluster, Node, Edge
from diagrams.aws.security import IAM
from diagrams.onprem.database import MongoDB
from diagrams.onprem.queue import RabbitMQ
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.programming.framework import Flask
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.language import Cython

# Define the main clusters based on the architecture summary
data_layer = Cluster("Data Layer (MongoDB/EVE/RDF)", 0.5)
computation_layer = Cluster("Computation Layer (Library/Model)", 1.0)
api_gateway = Cluster("API Gateway (Model Server)", 2.0)
semantic_layer = Cluster("Semantic Layer (Metadata Registry)", 3.0)
client_layer = Cluster("Client Layer (CLI/Macros)", 4.0)
external_simulation = Cluster("External Simulation (Future)", 5.0)

# Define nodes
# Data Layer: MongoDB, RDF Metadata, EVE Data Server
data_mongodb = Node("Database", "MongoDB", color="blue", label="MongoDB\n(Data & Results)")
data_rdf = Node("Document", "model_list.rdf", color="green", label="RDF Metadata\nCatalog")
data_eve = Node("Web Server", "Flask + EVE", color="orange", label="Data Server\n(Flask/EVE)")

# Computation Layer: Library, Model Class
comp_lib = Node("Library", "concentration_library.py", color="purple", label="Concentration\nLibrary (NumPy/Cython)")
comp_model = Node("Class", "model.py", color="blue", label="Index Class\n(Template Method)")
comp_bootstrap = Node("Process", "Bootstrap Resampling", color="red", label="Confidence\nInterval Est.")

# API Gateway: Model Server
api_server = Node("Web Server", "model_server", color="orange", label="Model Server\n(Flask API Gateway)")
api_routes = Node("Text", "Routes", color="black", label="/{model_name}")

# Semantic Layer: RDF files
sem_gini = Node("Document", "Gini_Index.rdf", color="green", label="Gini Index\nMetadata")
sem_hhi = Node("Document", "HHI_Index.rdf", color="green", label="HHI Index\nMetadata")
sem_shannon = Node("Document", "Shannon_Index.rdf", color="green", label="Shannon Index\nMetadata")

# Client Layer: Explorers, Macros
cli_client = Node("Application", "explorer.py", color="purple", label="CLI Explorer")
legacy_client = Node("Application", "libreoffice_macros.py", color="purple", label="LibreOffice\nMacro Bridge")

# External Simulation (Partial)
ext_sim = Node("Library", "C++ Simulation Engine", color="gray", label="C++ Simulation\nEngine")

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