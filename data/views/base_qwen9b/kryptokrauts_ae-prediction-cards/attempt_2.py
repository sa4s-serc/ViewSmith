from diagrams import Cluster, User, Edge
from diagrams.programming.framework import React
from diagrams.onprem.web import Nginx
from diagrams.onprem.security import Firewall
from diagrams.onprem.blockchain import Aeternity
from diagrams.onprem.iac import DockerCompose
from diagrams.programming.language import Java
from diagrams.programming.runtime import Docker
from diagrams.k8s.controlplane import API

# Define the architectural view for Kryptokrauts AE Prediction Cards
# Focus: Hybrid Architecture (On-chain State + Off-chain Logic)

# --- User Layer ---
user_layer = User("User", "Prediction Market Participant")

# --- Frontend Layer ---
frontend = Cluster("Frontend (SPA)", [
    React("React + TypeScript"),
    Box("PredictionCardsApiProvider", "Global Context for Wallet & Chain"),
    Box("NewEventForm", "Create Prediction Event"),
    Box("EventDashboard", "Discover & Filter Events"),
    Box("PredictionDetails", "Rent NFT / Claim Winnings"),
])

# --- Edge / Gateway Layer ---
edge_layer = Cluster("Edge Layer", [
    Nginx("NGINX Proxy"),
    Firewall("CORS & Security"),
])

# --- Blockchain Layer (The Immutable State Machine) ---
blockchain = Cluster("Blockchain: Aeternity", [
    Aeternity("Aeternity Node"),
    Box("PredictionCards.aes", "Sophia Smart Contract"),
        Box("State Machine", "CREATED -> ACTIVE -> CLOSED -> ORACLE_PROCESSED"),
        Box("Dynamic Rental", "Time-weighted NFT Rent"),
        Box("HODL Logic", "Winner Determination"),
        Box("Proportional Payout", "Pot Distribution"),
    Box("PredictionCardsInterface.aes", "Interface Contract"),
    Box("IPFS", "NFT Image Storage"),
])

# --- Off-Chain Backend Services (The Logic Engine) ---
backend = Cluster("Off-Chain Microservices", [
    Cluster("Process Prediction Service (Spring Boot)", [
        Box("Lifecycle Orchestrator", "Manages State Transitions"),
        Box("Chain Interaction", "Signs Tx for Start/Close"),
        Box("AENS Manager", "Updates predictioncards.chain"),
    ]),
    Cluster("Oracle Service (Quarkus)", [
        Box("Price Poller", "Scans CLOSED events"),
        Box("CoinGecko Client", "Fetches Asset Price"),
        Box("Query Responder", "Signs Tx for Oracle Response"),
        Box("AENS Manager", "Extends TTL"),
    ]),
])

# --- External Dependencies ---
external = Cluster("External Services", [
    Box("CoinGecko API", "Historical Price Data"),
    Box("Aeternity Name Service (AENS)", "DNS-like Resolution"),
])

# --- Infrastructure & DevOps ---
infrastructure = Cluster("Infrastructure & DevOps", [
    Box("Local Testnet (Docker)", "lima_testnet Network"),
    Box("Sophia Compiler", "Compiles .aes to Java"),
    Box("CI/CD Pipeline", "Maven/Conda Testing"),
])

# --- Connections & Data Flow ---

# 1. User Interaction Flow
user_layer >> frontend
frontend >> edge_layer["NGINX Proxy"]
edge_layer["NGINX Proxy"] >> frontend

# 2. Frontend <-> Blockchain Interaction
# Frontend connects directly to the node via the frontend provider
frontend <--> blockchain["Aeternity Node"]
# Frontend reads state (UI updates)
frontend <--> blockchain["PredictionCards.aes"]
# Frontend writes state (Rent NFT, Claim)
frontend >> blockchain["PredictionCards.aes"]

# 3. Blockchain Internal Logic
# The contract reads/writes IPFS for images
blockchain["PredictionCards.aes"] <--> blockchain["IPFS"]

# 4. Backend Service Logic
# Process Service triggers Oracle when event closes
backend["Lifecycle Orchestrator"] >> backend["Oracle Service (Quarkus)"]

# Oracle Service fetches data from external API
backend["Price Poller"] >> external["CoinGecko API"]

# Oracle Service submits response to Blockchain
backend["Query Responder"] >> blockchain["PredictionCards.aes"]

# Backend Services interact with Blockchain (via Node)
backend["Chain Interaction"] << blockchain["Aeternity Node"]
backend["Query Responder"] << blockchain["Aeternity Node"]

# AENS resolution for both Frontend and Backend
frontend <--> external["Aeternity Name Service (AENS)"]
backend["AENS Manager"] <--> external["Aeternity Name Service (AENS)"]

# 5. Infrastructure Support
infrastructure["Local Testnet (Docker)"] <--> blockchain["Aeternity Node"]
infrastructure["Local Testnet (Docker)"] <--> backend

# Styling
# Apply specific shapes and labels for clarity
frontend.update("Frontend (React/TypeScript)")
blockchain.update("Blockchain: Aeternity")
backend.update("Off-Chain Microservices")
infrastructure.update("DevOps & Infra")

# Render Diagram
with Box("Architectural View: Kryptokrauts AE Prediction Cards"):
    user_layer
    frontend
    edge_layer
    blockchain
    backend
    external
    infrastructure

    # Layout hints (implicit in diagrams library flow)
    user_layer >> frontend >> edge_layer
    edge_layer >> frontend
    frontend <--> blockchain
    frontend <--> external
    blockchain <--> backend
    backend <--> external
    backend <--> infrastructure
    blockchain <--> infrastructure