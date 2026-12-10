from diagrams import Diagram, Cluster, Node
from diagrams.aws.general import Client, Internet
from diagrams.programming.framework import React, Quarkus, Spring
from diagrams.programming.language import Java, TypeScript, Sophia
from diagrams.aws.blockchain import Blockchain
from diagrams.onprem.network import Nginx
from diagrams.programming.flowchart import Decision
from diagrams.aws.general import Generic
from diagrams.onprem.storage import IPFS

diagram = Diagram("Kryptokraut's Aeternity Prediction Cards Architecture", show_source=True)

# Define Node Styles
style_blockchain = "style='fill:#2c3e50,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_frontend = "style='fill:#2c3e50,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_backend_oracle = "style='fill:#2980b9,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_backend_process = "style='fill:#27ae60,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_infrastructure = "style='fill:#7f8c8d,stroke:#1a252f,stroke-width:1px,fill-opacity:0.5'"
style_external = "style='fill:#f39c12,stroke:#1a252f,stroke-width:1px,fill-opacity:0.7'"

# 1. External Clients & Oracle Source
clients = Cluster("External Clients")
clients.add(Client("User Wallet (Superhero SDK)", shape="client", style=style_frontend))
clients.add(Generic("CoinGecko API", shape="label", style=style_external))

# 2. Frontend
frontend = Cluster("Frontend (React/TypeScript)")
frontend.add(React("React App", shape="component", style=style_frontend))
frontend.add(TypeScript("TypeScript Logic", shape="label", style=style_frontend))
frontend.add(Generic("Wallet Connection (Superhero SDK)", shape="label", style=style_frontend))
frontend.add(Generic("Unit Conversion Layer (Transformer)", shape="label", style=style_frontend))

# 3. Backend Services
backend = Cluster("Backend Services")
backend.add(Quarkus("Oracle Service (Quarkus)", shape="server", style=style_backend_oracle))
backend.add(Spring("Process Prediction Service (Spring)", shape="server", style=style_backend_process))

# 4. Blockchain Layer
blockchain = Cluster("Blockchain - Aeternity (Sophia)")
blockchain.add(Sophia("Sophia Contract (PredictionCards.aes)", shape="subprocess", style=style_blockchain))
blockchain.add(Generic("Application ENS (predictioncards.chain)", shape="label", style=style_blockchain))

# 5. Off-Chain Storage
storage = Cluster("Off-Chain Storage")
storage.add(IPFS("NFT Artwork (Pinata/IPFS)", shape="disk", style=style_infrastructure))

# Connections and Data Flow

# Clients to Frontend
diagram + clients("User Wallet") >> frontend("React App")
diagram + clients("CoinGecko API") >> frontend("Unit Conversion Layer")

# Frontend to Blockchain (Direct Interaction for ENS/Contracts)
diagram + frontend("React App") >> blockchain("Application ENS")
diagram + frontend("React App") >> blockchain("Sophia Contract")

# Frontend to Backend Services
diagram + frontend("React App") >> backend("Process Prediction Service")
diagram + frontend("React App") >> backend("Oracle Service")

# Backend to Blockchain
diagram + backend("Process Prediction Service") >> blockchain("Sophia Contract")
diagram + backend("Process Prediction Service") >> storage("NFT Artwork (IPFS)") # Mentions IPFS storage in metadata

# Oracle Service to External Data & Internal Logic
diagram + backend("Oracle Service") >> clients("CoinGecko API")

# Internal Service Logic (Decision Points)
diagram + backend("Oracle Service") >> backend("Process Prediction Service")
diagram + backend("Process Prediction Service") >> Decision("Outcome Decision (Higher/Lower)", shape="decision", style="fill:#e67e22,stroke:#1a252f,stroke-width:2px")
diagram + backend("Process Prediction Service") >> blockchain("Sophia Contract") # Trigger contract execution

# Infrastructure/Testing Context
infra = Cluster("Testing Infrastructure (Docker Compose)")
infra.add(Nginx("Nginx Proxy", shape="label", style=style_infrastructure))
infra.add(Blockchain("Local Node (Lima Network)", shape="label", style=style_blockchain))
diagram + infra("Nginx Proxy") >> frontend("React App")
diagram + infra("Local Node") >> blockchain("Sophia Contract")