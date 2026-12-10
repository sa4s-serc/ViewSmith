from diagrams import CL, Cloud
from diagrams.aws.general import Client
from diagrams.aws.blockchain import Blockchain
from diagrams.firebase.develop import Authentication
from diagrams.firebase.develop import Firestore
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.programming.framework import Vue
from diagrams.programming.framework import NodeJS
from diagrams.programming.language import Solidity
from diagrams.programming.language import Javascript
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Action
from diagrams.programming.flowchart import InputOutput

# Define the phases of the system
phase_blockchain = StartEnd("Blockchain Layer", "Blockchain Layer")
phase_backend = StartEnd("Backend Services", "Backend Services")
phase_frontend = StartEnd("Frontend Application", "Frontend Application")

# Create the diagram
diagram = CL("GaiaX fLibra Architecture", scale=2)

# --- Blockchain Layer ---
with phase_blockchain:
    # Libra for currency
    libra_layer = Cloud("Libra Layer")
    libra_layer.add("Libra Identity", Client)
    libra_layer.add("Flibra Smart Contract", Blockchain)
    libra_layer.add("ItemDetail Metadata", Blockchain)
    
    # Ethereum for logic and state
    eth_layer = Cloud("Ethereum Layer")
    eth_layer.add("Ethereum Identity", Client)
    eth_layer.add("Contract Logic", Blockchain)
    
    # Connections within Blockchain layer
    libra_layer << libra_layer >>
    eth_layer << eth_layer >>

# --- Backend Services ---
with phase_backend:
    backend_cluster = Cloud("Backend Services", color="#7857A5")
    backend_cluster.add("Elasticsearch", Elasticsearch)
    backend_cluster.add("Firebase Firestore", Firestore)
    backend_cluster.add("Sync Engine", NodeJS)
    backend_cluster.add("Search Optimizer", NodeJS)
    backend_cluster.add("Registration", NodeJS)
    backend_cluster.add("DeleteItem", NodeJS)
    
    # Connections within Backend
    backend_cluster << backend_cluster >>

# --- Frontend Application ---
with phase_frontend:
    frontend_app = Cloud("Frontend Application", color="#C43E2D")
    frontend_app.add("Nuxt.js (Vue.js)", Vue)
    frontend_app.add("Web3.js", NodeJS)
    frontend_app.add("IPFS Client", NodeJS)
    frontend_app.add("Vuex State", Client)
    
    # Connections within Frontend
    frontend_app << frontend_app >>

# --- Interconnections ---

# Blockchain <-> Frontend: Event-Driven Communication
diagram += Blockchain("Flibra") >> Blockchain("ItemDetail") >> Blockchain("Libra Identity")
diagram += Blockchain("Flibra") >> Blockchain("ItemDetail") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("ItemDetail") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Backend
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")

# Frontend <-> Blockchain
diagram += Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum Identity")
diagram += Blockchain("Flibra") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Ethereum Identity") >> Blockchain("Flibra") >> Blockchain("Ethereum