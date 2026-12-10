from diagrams import Cloud, Cluster, User, Edge, Box
from diagrams.aws.general import Client
from diagrams.programming.framework import Spring, Quarkus, React
from diagrams.onprem.web import Nginx
from diagrams.onprem.database import Cassandra
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import Vpc
from diagrams.programming.language import Java
from diagrams.programming.runtime import Docker
from diagrams.onprem.iac import DockerCompose
from diagrams.k8s.controlplane import API
from diagrams.onprem.blockchain import Aeternity

# Define the architectural view for Kryptokrauts AE Prediction Cards
# This represents a hybrid architecture with on-chain smart contracts and off-chain microservices.

# --- User Layer ---
user_layer = User("User", "Prediction Market User")

# --- Frontend ---
frontend = Cluster("Frontend (React/TypeScript)", [
    Box("PredictionCardsApiProvider", "React Context for Wallet & API"),
    Box("NewEventForm", "Create Prediction"),
    Box("EventDashboard", "Discover Events"),
    Box("PredictionDetails", "Rent NFT / Claim"),
])

# --- Edge / Gateway ---
gateway = Cluster("Edge Layer", [
    Nginx("NGINX Proxy"),
])

# --- Blockchain Layer (Immutable State) ---
blockchain = Cluster("Blockchain: Aeternity", [
    Aeternity("Aeternity Node"),
    Box("PredictionCards.aes", "Sophia Smart Contract"),
    Box("PredictionCardsInterface.aes", "Interface Contract"),
    Box("IPFS", "NFT Image Storage"),
])

# --- Off-Chain Backend Services ---
backend = Cluster("Off-Chain Microservices", [
    Cluster("Process Prediction Service (Spring Boot)", [
        Box("Lifecycle Orchestrator", "Manages CREATED->ACTIVE->CLOSED states"),
        Box("Chain Interaction", "Interacts with Contract"),
        Box("AENS Manager", "Manages predictioncards.chain"),
    ]),
    Cluster("Oracle Service (Quarkus)", [
        Box("Price Poller", "Fetches CoinGecko API"),
        Box("Query Responder", "Submits Oracle Response"),
        Box("AENS Manager", "Extends TTL"),
    ]),
])

# --- External Dependencies ---
external = Cluster("External Services", [
    Box("CoinGecko API", "Price Data Source"),
    Box("Aeternity Name Service (AENS)", "DNS-like resolution"),
])

# --- Infrastructure & DevOps ---
infrastructure = Cluster("Infrastructure & DevOps", [
    Box("Local Testnet Network", "lima_testnet"),
    Box("Sophia Compiler", "Compiles .aes to Java"),
    Box("Docker Compose", "Orchestrates Local Env"),
    Box("CI/CD Pipeline", "Conda/Maven for Contracts"),
])

# --- Connections & Data Flow ---

# User interacts with Frontend
user_layer >> frontend

# Frontend serves through NGINX
frontend >> gateway
gateway >> frontend

# Frontend reads from Blockchain (Read-only interaction)
frontend <--> blockchain

# Blockchain interacts with Backend Services (via API calls from services)
# The backend services hold keys and sign transactions
backend <--> blockchain

# Backend Service Logic
# Process Service manages lifecycle
backend["Process Prediction Service (Spring Boot)"] >> backend["Lifecycle Orchestrator"]
backend["Process Prediction Service (Spring Boot)"] >> backend["AENS Manager"]

# Oracle Service fetches data
backend["Oracle Service (Quarkus)"] >- external["CoinGecko API"]

# Backend services communicate with each other (e.g., Process Service triggers Oracle)
backend["Process Prediction Service (Spring Boot)"] >> backend["Oracle Service (Quarkus)"]

# Backend services update Blockchain
backend["Oracle Service (Quarkus)"] >> blockchain
backend["Process Prediction Service (Spring Boot)"] >> blockchain

# Infrastructure supports everything
infrastructure <--> blockchain
infrastructure <--> backend

# Styling
user_layer = user_layer.update("User")
frontend = frontend.update("Frontend (SPA)")
blockchain = blockchain.update("Blockchain Layer")
backend = backend.update("Off-Chain Services")
infrastructure = infrastructure.update("DevOps & Infra")

# Generate Diagram
graph = graphviz.Graph()

# Add nodes
graph.node("User", "User", shape='person')
graph.node("Frontend", "Frontend (React/TypeScript)", shape='box')
graph.node("NGINX", "NGINX Proxy", shape='box')
graph.node("AE_Contract", "PredictionCards.aes (Sophia)", shape='hexagon')
graph.node("Process_Service", "Process Prediction Service (Spring)", shape='box')
graph.node("Oracle_Service", "Oracle Service (Quarkus)", shape='box')
graph.node("CoinGecko", "CoinGecko API", shape='box')
graph.node("AENS", "Aeternity Name Service", shape='box')
graph.node("IPFS", "IPFS", shape='box')
graph.node("Testnet", "Local Testnet (Docker)", shape='box')

# Edges
graph.edge("User", "Frontend", label="Browses UI")
graph.edge("Frontend", "NGINX", label="HTTPS")
graph.edge("NGINX", "AE_Contract", label="Read State")
graph.edge("Frontend", "AE_Contract", label="Rent/Claim (Signed Tx)")
graph.edge("Process_Service", "AE_Contract", label="Start/Close Event")
graph.edge("Oracle_Service", "AE_Contract", label="Submit Oracle Response")
graph.edge("AE_Contract", "IPFS", label="Store NFT Images")
graph.edge("Oracle_Service", "CoinGecko", label="Fetch Price Data")
graph.edge("Process_Service", "AENS", label="Update Record")
graph.edge("Oracle_Service", "AENS", label="Extend TTL")
graph.edge("Testnet", "AE_Contract", label="Hosts Node")
graph.edge("Testnet", "Process_Service", label="Connects to Node")
graph.edge("Testnet", "Oracle_Service", label="Connects to Node")

# Render
graph.view("kryptokrauts_architecture.gv", prog="dot")