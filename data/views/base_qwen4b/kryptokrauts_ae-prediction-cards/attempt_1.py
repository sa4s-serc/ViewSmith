from diagrams import Cluster, Diagram, Box
from diagrams.aws.general import Client, Internet, Server
from diagrams.programming.framework import React, Spring, Quarkus
from diagrams.programming.language import Java, TypeScript, Sophia
from diagrams.aws.blockchain import Blockchain
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.gis.server import IPFS
from diagrams.onprem.iac import Docker

diagram = Diagram("Kryptokraut's Aeternity Prediction Cards", show_code=True)

# Define Styles for visual distinction
style_blockchain = "style='fill:#2c3e50,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_frontend = "style='fill:#2c3e50,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_backend_oracle = "style='fill:#2980b9,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_backend_process = "style='fill:#27ae60,stroke:#1a252f,stroke-width:2px,fill-opacity:0.7'"
style_infrastructure = "style='fill:#7f8c8d,stroke:#1a252f,stroke-width:1px,fill-opacity:0.5'"

# 1. Frontend Layer
frontend_cluster = Cluster("Frontend", "frontend")
frontend_cluster.add(React("React App", shape="rect", style=style_frontend))
frontend_cluster.add(TypeScript("TypeScript", shape="label", style="fill:#fff,stroke:#000"))
frontend_cluster.add(Box("Wallet Connection (Superhero SDK)", shape="rect", style=style_frontend))
frontend_cluster.add(Box("UI Components (Styled Components)", shape="rect", style=style_frontend))
frontend_cluster.add(Box("Unit Conversion Layer", shape="rect", style=style_frontend))

# 2. Backend Services Layer
backend_oracle_cluster = Cluster("Backend - Oracle Service", "oracle-service")
backend_oracle_cluster.add(Quarkus("Oracle Service", shape="subprocess", style=style_backend_oracle))
backend_oracle_cluster.add(Box("CoinGecko API (External)", shape="label", style=style_backend_oracle))
backend_oracle_cluster.add(Box("TTL & Registration Logic", shape="rect", style=style_backend_oracle))

backend_process_cluster = Cluster("Backend - Process Service", "process-predication-service")
backend_process_cluster.add(Spring("Process Service", shape="subprocess", style=style_backend_process))
backend_process_cluster.add(Box("Quartz Scheduler (Jobs)", shape="rect", style=style_backend_process))
backend_process_cluster.add(Box("Aeternity SDK Client", shape="rect", style=style_backend_process))

# 3. Blockchain Layer
blockchain_cluster = Cluster("Blockchain - Aeternity (Lima/Prod)", "blockchain")
blockchain_cluster.add(Sophia("Sophia Contract", shape="subprocess", style=style_blockchain))
blockchain_cluster.add(Box("NFT Artwork (IPFS)", shape="label", style=style_blockchain))
blockchain_cluster.add(Box("Application ENS (predictioncards.chain)", shape="label", style=style_blockchain))

# 4. Infrastructure Layer
infra_cluster = Cluster("Infrastructure", "infrastructure")
infra_cluster.add(Docker("Docker Compose (Local Test)", shape="label", style=style_infrastructure))
infra_cluster.add(Prometheus("Monitoring & Alerts", shape="label", style=style_infrastructure))
infra_cluster.add(Grafana("Dashboard UI", shape="label", style=style_infrastructure))
infra_cluster.add(Blockchain("Local Node (Lima Network)", shape="label", style=style_blockchain))

# Connections and Data Flow

# Frontend to Blockchain (Direct Interaction)
diagram + React("React App") >> Blockchain("Sophia Contract")
diagram + React("React App") >> Blockchain("Application ENS")
diagram + React("React App") >> Blockchain("NFT Artwork")

# Frontend to Backend (Oracle & Process)
diagram + React("React App") >> backend_oracle_cluster("Oracle Service")
diagram + React("React App") >> backend_process_cluster("Process Service")

# Backend to Blockchain
diagram + backend_process_cluster("Process Service") >> blockchain_cluster("Sophia Contract")
diagram + backend_process_cluster("Process Service") >> blockchain_cluster("NFT Artwork")

# Backend Oracle to Blockchain
diagram + backend_oracle_cluster("Oracle Service") >> blockchain_cluster("Sophia Contract")

# Internal Service Communications
diagram + backend_oracle_cluster("CoinGecko API") >> backend_oracle_cluster("Oracle Service")

# Infrastructure/Testing
diagram + infra_cluster("Docker Compose") >> infra_cluster("Local Node")
diagram + infra_cluster("Local Node") >> infra_cluster("Sophia Contract")