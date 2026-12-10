from diagrams.general import OnPrem
from diagrams.programming.framework import FastAPI, Hexagonal
from diagrams.programming.language import Python
from diagrams.programming.flowchart import Process
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import Consul
from diagrams.onprem.iac import Terraform
from diagrams.onprem.database import Cassandra
from diagrams.onprem.monitoring import Grafana
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Decision
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.onprem.vcs import Git
from diagrams.k8s.controlplane import K8S
from diagrams.aws.general import Client
from diagrams.onprem.workflow import Airflow
from diagrams.programming.flowchart import Sequence

# Define the graph
g = Graph("TIBC Architecture: Terse Interchain Communication", direction="LR")

# 1. External Interface & Clients
g += Client("Light Client", "State Verification (Tendermint/BSC/Eth)", shape="client", color="#2c3e50")
g += Client("Relayer", "Packet Execution & State Scanning", shape="client", color="#2c3e50")
g += Node("External Wallets", "Users/Off-chain Entities", shape="device", color="#95a5a6")

# 2. Host Infrastructure (ICS-024) - The Foundation
# Encapsulated as a container
g += Hexagonal("Host Environment", "ICS-024 Compliance", fill_color="#ecf0f1", color="#7f8c8d")
# Inside Hexagonal
g += Node("Provable Store", "State/Merkle Proofs", shape="database", color="#f1c40f", fill_color="#f1c40f")
g += Node("Private Store", "Transient/Cache Data", shape="database", color="#3498db", fill_color="#3498db")
g += Node("Host Functions", "Time/Port Binding/Logs", shape="process", color="#2ecc71", fill_color="#2ecc71")
g += Node("Event Logging", "Exception Handling", shape="database", color="#9b59b6", fill_color="#9b59b6")

# 3. Transport Layer (TAO) - Opaque Packet Routing
g += Hexagonal("TIBC Handler", "Opaque Packet Routing (TAO)", fill_color="#d6eaf8", color="#2980b9")
# Inside TIBC Handler
g += Node("Routing Module", "Auto-Routing (ICS-026)", shape="process", color="#e67e22", fill_color="#e67e22")
g += Node("Packet Lifecycle", "Create -> Transmit -> Ack -> Clean", shape="sequence", color="#34495e", fill_color="#34495e")
g += Node("Consensus Client", "State Verification (Tendermint/BSC/Eth)", shape="database", color="#e74c3c", fill_color="#e74c3c")
g += Node("Timeout Logic", "Ack/Timeout Handling", shape="process", color="#8e44ad", fill_color="#8e44ad")

# 4. Application Layer (TICS) - NFT Transfer
g += Hexagonal("NFT Transfer Standard", "TICS-030: Escrow & Minting", fill_color="#fadbd8", color="#c0392b")
# Inside NFT Transfer
g += Node("Escrow Contract", "Locking/Unlocking Logic", shape="database", color="#d35400", fill_color="#d35400")
g += Node("Path Encoder", "Class Field Path Encoding", shape="process", color="#16a085", fill_color="#16a085")
g += Node("Opaque Packet Interface", "App Logic Abstraction", shape="rectangle", color="#7f8c8d", fill_color="#7f8c8d")

# 5. Coordination Layer (Off-chain)
g += Hexagonal("Relayer Logic", "ICS-018: State Scanning & Execution", fill_color="#ebf5fb", color="#27ae60")
# Inside Relayer Logic
g += Node("Packet Queue", "Relayer Buffer", shape="database", color="#bdc3c7", fill_color="#bdc3c7")
g += Node("Client State", "Synced State (Tendermint)", shape="database", color="#f39c12", fill_color="#f39c12")
g += Node("Datagram Builder", "Packet Construction", shape="process", color="#1abc9c", fill_color="#1abc9c")

# 6. Automation & Infrastructure
g += Node("CI/CD Pipeline", "Specification & Integration", shape="folder", color="#34495e", fill_color="#34495e")
g += Node("Git Repository", "Core Semantics (ICS-002, ICS-004)", shape="vcs", color="#333", fill_color="#333")
g += Node("Orchestration", "Deployment & Monitoring", shape="process", color="#8e44ad", fill_color="#8e44ad")

# Connections (Connections)

# External to Host Infrastructure
g += External Wallets --[Signs]--> Light Client
g += External Wallets --[Requests]--> Relayer

# Light Client to Host
g += Light Client --[Verifies]--> Host Functions
g += Light Client --[Requests]--> Provable Store
g += Light Client --[Queries]--> Consensus Client

# Relayer to Host
g += Relayer --[Executes]--> Private Store
g += Relayer --[Monitors]--> Client State
g += Relayer --[Pushes]--> Packet Queue

# TIBC Handler to Host
g += TIBC Handler --[Routes]--> Routing Module
g += Routing Module --[Decides]--> Packet Lifecycle
g += Packet Lifecycle --[Uses]--> Consensus Client
g += Packet Lifecycle --[Uses]--> Timeout Logic
g += Packet Lifecycle --[Writes]--> Provable Store

# TIBC Handler to Application
g += TIBC Handler --[Exposes]--> Opaque Packet Interface
g += Opaque Packet Interface --[Triggers]--> NFT Transfer Standard
g += NFT Transfer Standard --[Uses]--> Escrow Contract
g += NFT Transfer Standard --[Implements]--> Path Encoder
g += Path Encoder --[Updates]--> Escrow Contract

# Relayer to TIBC Handler
g += Relayer --[Submits]--> Packet Queue
g += Packet Queue --[Fulfills]--> Packet Lifecycle
g += Relayer --[Updates]--> Client State
g += Client State --[Synchronizes]--> Consensus Client

# Infrastructure Layer
g += CI/CD Pipeline --[Deploys]--> Git Repository
g += Git Repository --[Version]--> TIBC Handler
g += Git Repository --[Version]--> Host Environment
g += Orchestration --[Monitors]--> TIBC Handler
g += Orchestration --[Monitors]--> Relayer Logic
g += Grafana --[Visualizes]--> Orchestration

# Output
g.draw("tIBC_architecture_view", format="png")