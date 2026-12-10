from diagrams import Cloud, Cluster, User, Graph, Box
from diagrams.aws.general import Client
from diagrams.onprem.database import MongoDB
from diagrams.onprem.network import HTTP
from diagrams.onprem.server import Flask, Docker
from diagrams.programming.framework import FastAPI
from diagrams.k8s.compute import Pod, Deployment
from diagrams.programming.language import Python

# Define the style and context
theme = Graph()

# --- Users ---
with Client("Client Explorer") as explorer:
    pass

# --- Client/Edge Layer ---
with Cluster("Client Layer (Edge & Automation)") as client_layer:
    with Box("Office Automation"):
        excel_macro = Python("LibreOffice UNO Macros", "libreoffice_macros.py")
        npl_template = Box("Spreadsheet Template", "NPL_Template_Calculation.xlsx")
    
    with Box("Discovery & Simulation"):
        explorer_node = Client("Client Explorer", "explorer.py")

# --- Semantic Registry & Discovery ---
with Cluster("Semantic Registry & Discovery") as registry_layer:
    with Box("Dynamic Metadata Store"):
        model_list_rdf = Box("Model Registry (RDF/JSON-LD)", "model_list.rdf")
        gini_rdf = Box("Gini Index Ontology", "Gini_Index.rdf")
        hhi_rdf = Box("HHI Index Ontology", "HHI_Index.rdf")
        shannon_rdf = Box("Shannon Index Ontology", "Shannon_Index.rdf")

# --- API Gateway Layer ---
with Cluster("API Gateway & Services") as api_layer:
    with Box("Model Server (Logic Layer)"):
        flask_server = Flask("Model Server", "model_server.py")
        flask_server.python = "Python (Flask)"
        flask_server.port = 5012
        
        with Box("Strategy Pattern Engine"):
            compute_engine = Python("Compute Engine", "compute.py")
            concentration_lib = Python("Concentration Library", "concentration_library.py")
            compute_engine += concentration_lib
            
            strategy_map = Box("Strategy Dictionary", "Strategy Pattern")
            compute_engine |= strategy_map
            
            with strategy_map:
                gini_strategy = Box("Gini Strategy", "calculate_gini()")
                hhi_strategy = Box("HHI Strategy", "calculate_hhi()")
                shannon_strategy = Box("Shannon Strategy", "calculate_shannon()")

    with Box("Data Server (Persistence Layer)"):
        eve_api = FastAPI("Data Server API", "data_server/run.py")
        eve_api.python = "Python (Eve/Cerberus)"
        eve_api.port = 5011

# --- Data Layer ---
with Cluster("Data Persistence Layer") as data_layer:
    mongodb = MongoDB("MongoDB Cluster", "db_27017")
    collections = Box("Collections")
    with collections:
        obligor_docs = Box("Obligor Details", "obligor_schema")
        exposure_docs = Box("Exposure at Default", "exposure_data")
        pdef_docs = Box("Probability of Default", "pdef_data")
        calc_tickets = Box("Calculation Tickets", "calculations.inputs/outputs")

# --- Interactions ---

# 1. User Interaction
excel_macro >> npl_template
explorer_node >> model_list_rdf
explorer_node >> flask_server

# 2. Discovery Flow
explorer_node >> model_list_rdf
model_list_rdf -[style="orthogonal",label="RDF/JSON-LD"]- gini_rdf
model_list_rdf -[style="orthogonal",label="RDF/JSON-LD"]- hhi_rdf
model_list_rdf -[style="orthogonal",label="RDF/JSON-LD"]- shannon_rdf

# 3. Calculation Flow (Ticket Based)
# Client sends ticket to Model Server
explorer_node >> flask_server

# Model Server fetches data from Data Server
flask_server >> eve_api
eve_api >> mongodb
mongodb -[style="orthogonal",label="Fetch Data"]<- flask_server

# Model Server executes logic
flask_server >> compute_engine
compute_engine -[style="orthogonal",label="Aggregation (Pandas)"]- concentration_lib

# Model Server returns result
flask_server >> explorer_node

# 4. Data Separation Boundary (Explicit)
flask_server -[style="orthogonal",label="Data-Logic Separation"]- eve_api

# 5. Ticket Lifecycle
flask_server >> calc_tickets
calc_tickets -[style="orthogonal",label="Async/Job Queue"]- flask_server