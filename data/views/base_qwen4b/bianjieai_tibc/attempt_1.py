from diagrams import Cloud, Node, Graph
from diagrams.aws.general import Internet, InternetGateway, Cloud as AWSCloud
from diagrams.aws.security import IAM
from diagrams.onprem.network import Consul
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.database import Cassandra
from diagrams.onprem.iac import Terraform
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.flowchart import Process, Decision

# Define the graph
g = Graph("TIBC Architecture: Terse Interchain Communication", direction="BT")

# 1. Internet & External Traffic
g += Internet("Internet")
g += InternetGateway("Internet Gateway")

# 2. Host Infrastructure (Host-Environments ICS-024)
# Provable Store for state proofs
g += Node("Provable Store", "Merkle Proofs", shape="database", color="#4E90CE")
# Private Store for transient data
g += Node("Private Store", "Transient Data", shape="database", color="#E8C34D")
# Time & Ports functions
g += Node("Host Functions", "Time/Port Binding", shape="process", color="#82B366")

# 3. TAO (Transport/Access) Layer
# Light Client for verification
g += Node("Light Client", "State Verification", shape="client", color="#996633")
# Router for automated routing (ICS-026)
g += Node("Routing Module", "Auto-Routing (ICS-026)", shape="cloud", color="#E75480")
# Packet Lifecycle Management
g += Node("Packet Lifecycle", "Create -> Transmit -> Ack -> Clean", shape="process", color="#5499C7")

# 4. Relayer Layer (Off-chain Engine)
# ICS-018 Relayer
g += Node("Relayer", "State Scanning & Packet Execution", shape="cloud", color="#C73EB5")
g += Node("Relayer State", "Client State", shape="database", color="#4E90CE")
g += Node("Relayer Queue", "Packet Queue", shape="server", color="#E8C34D")

# 5. Application Layer (TICS)
# NFT Transfer Standard (TICS-030)
g += Node("NFT Transfer Module", "Escrow & Minting (TICS-030)", shape="cloud", color="#996633")
g += Node("Escrow Contract", "NFT Locking", shape="database", color="#E75480")
# Path Encoding for Multi-hop
g += Node("Path Encoder", "Class Field Path Encoding", shape="process", color="#82B366")

# 6. Core Semantics & Consensus Clients
# Light Client Creation/Update
g += Node("Light Client Semantics", "Create/Update/Upgrade (ICS-002)", shape="process", color="#4E90CE")
# Tendermint Integration
g += Node("Consensus Client", "Tendermint (Bisection/Merkle)", shape="cloud", color="#E8C34D")
# Ethereum Integration
g += Node("Consensus Client", "Ethereum (PoW/Forks)", shape="cloud", color="#E75480")

# 7. Security & Management
# IAM for access control
g += IAM("Identity & Access Management", "Access Control")
# Storage split visualization
g += Node("Storage Split", "Provable vs Private", shape="cylinder", color="#C73EB5")
# Monitoring
g += Grafana("Monitoring & Alerts", "Logging & Timeout Logic")

# Connections (Connectors)

# Internet to Gateway
g += Internet -- InternetGateway -- Host Functions

# Gateway to Hosts
g += InternetGateway -- Host Functions

# Hosts to Provable/Private
g += Host Functions -- Provable Store
g += Host Functions -- Private Store

# Light Client to Host Functions
g += Light Client -- Host Functions

# Light Client to Consensus Clients
g += Light Client -- Consensus Client
g += Light Client -- Consensus Client

# Routing Module to Packet Lifecycle
g += Routing Module -- Packet Lifecycle

# Relayer to Light Client
g += Relayer -- Light Client

# Relayer to Packet Queue
g += Relayer -- Relayer Queue
g += Relayer Queue -- Packet Lifecycle

# NFT Module to Escrow
g += NFT Transfer Module -- Escrow Contract

# Path Encoder to NFT Module
g += Path Encoder -- NFT Transfer Module

# Consensus Clients to Packet Lifecycle
g += Consensus Client -- Packet Lifecycle
g += Consensus Client -- Packet Lifecycle

# Security & Monitoring
g += IAM -- Routing Module
g += IAM -- NFT Transfer Module
g += Monitoring -- Relayer
g += Monitoring -- Host Functions

# Output
g.draw("tIBC_architecture_view", format="png")