from diagrams import Diagram, Node, Edge
from diagrams.aws.blockchain import Blockchain, SmartContract, BlockchainResource, ManagedBlockchain, BlockchainAsAService, Ledger
from diagrams.aws.compute import EC2, Lambda, ECS
from diagrams.aws.network import VPC, ELB, VPCPeering, DirectConnect
from diagrams.aws.security import IAM, KMS, WAF, Shield, SecurityHub
from diagrams.azure.compute import AKS, VM, AppService
from diagrams.azure.identity import ManagedIdentities, ActiveDirectory
from diagrams.gcp.compute import GKE
from diagrams.programming.framework import Angular
from diagrams.onprem.queue import Kafka
from diagrams.aws.database import DynamoDB, Aurora, RDS
from diagrams.aws.ml import SageMaker, AutoML
from diagrams.saas.cdn import Cloudflare
from diagrams.azure.integration import ServiceBus
from diagrams.aws.blockchain import HyperledgerFabric
from diagrams.aws.migration import DataSync
from diagrams.azure.database import CosmosDB
from diagrams.aws.ml import MachineLearning
from diagrams.aws.storage import S3
from diagrams.aws.management import CloudWatch, CloudWatchAlarm
from diagrams.aws.analytics import Kinesis
from diagrams.azure.identity import ActiveDirectoryConnectHealth

d = Diagram("ertis-research_lwm2m-blockchain", show=False)

# Frontend
d += Node("anomalyDetectionApp", "Angular 9.1.2 Frontend", fillcolor="#e8f4f8", color="#1a73e8")

# Backend
d += Node("mainApp", "Java/Spring Boot Backend", fillcolor="#fce4ec", color="#c62828")
d += Node("ServerLeshanApplication", "Leshan Server (Java)", fillcolor="#fff3e0", color="#ef6c00")
d += Node("ClientController", "REST Endpoints", fillcolor="#e1f5fe", color="#0277bd")
d += Node("AnomalyController", "Anomaly CRUD", fillcolor="#e1f5fe", color="#0277bd")
d += Node("ClientService", "Client Business Logic", fillcolor="#e1f5fe", color="#0277bd")
d += Node("AnomalyService", "Anomaly Logic", fillcolor="#e1f5fe", color="#0277bd")
d += Node("BlockchainService", "Web3j / Blockchain Orchestration", fillcolor="#e1f5fe", color="#0277bd")
d += Node("JwtUtility", "JWT Token Management", fillcolor="#e1f5fe", color="#0277bd")
d += Node("Converter", "Byte/Hex Encoding", fillcolor="#e1f5fe", color="#0277bd")

# Blockchain
d += Node("AnomalyStore", "AnomalyStore.sol", fillcolor="#c8e6c9", color="#388e3c")
d += Node("ClientStore", "ClientStore.sol", fillcolor="#c8e6c9", color="#388e3c")
d += Node("UserStore", "UserStore.sol", fillcolor="#c8e6c9", color="#388e3c")
d += Node("SmartContract", "Smart Contracts (Solidity)", fillcolor="#dcedc8", color="#558b2f")
d += Node("HyperledgerFabric", "Hyperledger Fabric", fillcolor="#c8e6c9", color="#388e3c")
d += Node("Ledger", "Immutable Ledger", fillcolor="#a5d6a7", color="#2e7d32")

# Leshan
d += Node("BootstrapServer", "Leshan Bootstrap Server", fillcolor="#fff9c4", color="#f9a825")
d += Node("Client", "Leshan Client", fillcolor="#fff9c4", color="#f9a825")
d += Node("Server", "Leshan Server", fillcolor="#fff9c4", color="#f9a825")

# Frontend services
d += Node("AuthService", "AuthService", fillcolor="#fff9c4", color="#f9a825")
d += Node("ClientService", "ClientService", fillcolor="#fff9c4", color="#f9a825")
d += Node("AnomalyService", "AnomalyService", fillcolor="#fff9c4", color="#f9a825")
d += Node("UserService", "UserService", fillcolor="#fff9c4", color="#f9a825")
d += Node("LoginService", "LoginService", fillcolor="#fff9c4", color="#f9a825")

# Models
d += Node("User", "User Model", fillcolor="#f3e5f5", color="#7b1fa2")
d += Node("Client", "Client Model", fillcolor="#f3e5f5", color="#7b1fa2")
d += Node("Credentials", "Credentials Model", fillcolor="#f3e5f5", color="#7b1fa2")
d += Node("Anomaly", "Anomaly Model", fillcolor="#f3e5f5", color="#7b1fa2")

# Leshan infrastructure
d += Node("Leshan", "Leshan Infrastructure", fillcolor="#e1bee7", color="#7b1fa2")

# Visualization
d += Node("ChartGenerator", "Plotly.js Charts", fillcolor="#f3e5f5", color="#7b1fa2")

# Infrastructure
d += Node("Docker", "Docker Containerization", fillcolor="#e1bee7", color="#7b1fa2")
d += Node("Kubernetes", "Kubernetes (1, 2, 4 replicas)", fillcolor="#e1bee7", color="#7b1fa2")
d += Node("AWS", "AWS Core Services", fillcolor="#e1bee7", color="#7b1fa2")
d += Node("Azure", "Azure Services", fillcolor="#e1bee7", color="#7b1fa2")
d += Node("GCP", "GCP Services", fillcolor="#e1bee7", color="#7b1fa2")

# Connections
d += Edge(d["anomalyDetectionApp"], d["mainApp"], "REST API", style="dashed", color="#1565c0")
d += Edge(d["mainApp"], d["ServerLeshanApplication"], "LwM2M Communication", style="dashed", color="#1565c0")
d += Edge(d["mainApp"], d["BlockchainService"], "Blockchain Interaction", style="solid", color="#2e7d32")
d += Edge(d["mainApp"], d["ClientController"], "REST Endpoints", style="solid", color="#0277bd")
d += Edge(d["mainApp"], d["AnomalyController"], "REST Endpoints", style="solid", color="#0277bd")
d += Edge(d["mainApp"], d["ClientService"], "Client Logic", style="solid", color="#0277bd")
d += Edge(d["mainApp"], d["AnomalyService"], "Anomaly Logic", style="solid", color="#0277bd")
d += Edge(d["mainApp"], d["JwtUtility"], "Authentication", style="solid", color="#4a148c")
d += Edge(d["mainApp"], d["Converter"], "Data Encoding", style="solid", color="#4a148c")

d += Edge(d["BootstrapServer"], d["Client"], "LwM2M Device Communication", style="solid", color="#0277bd")
d += Edge(d["Server"], d["Client"], "LwM2M Server Communication", style="solid", color="#0277bd")
d += Edge(d["BootstrapServer"], d["Server"], "Leshan Internal Communication", style="solid", color="#0277bd")

d += Edge(d["AnomalyStore"], d["BlockchainService"], "Smart Contract Interaction", style="solid", color="#2e7d32")
d += Edge(d["ClientStore"], d["BlockchainService"], "Smart Contract Interaction", style="solid", color="#2e7d32")
d += Edge(d["UserStore"], d["BlockchainService"], "Smart Contract Interaction", style="solid", color="#2e7d32")

d += Edge(d["ClientService"], d["Client"], "Client Data Access", style="solid", color="#0277bd")
d += Edge(d["AnomalyService"], d["Anomaly"], "Anomaly Data Access", style="solid", color="#0277bd")
d += Edge(d["UserService"], d["User"], "User Data Access", style="solid", color="#0277bd")
d += Edge(d["LoginService"], d["User"], "Authentication", style="solid", color="#4a148c")

d += Edge(d["ChartGenerator"], d["AnomalyService"], "Data Visualization", style="solid", color="#e91e63")
d += Edge(d["ChartGenerator"], d["AnomalyService"], "Data Visualization", style="solid", color="#e91e63")
d += Edge(d["ChartGenerator"], d["AnomalyService"], "Data Visualization", style="solid", color="#e91e63")

d += Edge(d["Docker"], d["mainApp"], "Container Deployment", style="solid", color="#e91e63")
d += Edge(d["Kubernetes"], d["mainApp"], "Orchestration", style="solid", color="#e91e63")
d += Edge(d["AWS"], d["mainApp"], "Cloud Infrastructure", style="solid", color="#e91e63")
d += Edge(d["Azure"], d["mainApp"], "Cloud Infrastructure", style="solid", color="#e91e63")
d += Edge(d["GCP"], d["mainApp"], "Cloud Infrastructure", style="solid", color="#e91e63")

d += Edge(d["MainApp"], d["AnomalyService"], "Anomaly Data Flow", style="solid", color="#2e7d32")
d += Edge(d["MainApp"], d["ClientService"], "Client Data Flow", style="solid", color="#2e7d32")
d += Edge(d["MainApp"], d["UserService"], "User Data Flow", style="solid", color="#2e7d32")

# Security annotations
d += Node("Security", "Security Layer (JWT, IAM, WAF, Shield, etc.)", fillcolor="#ffebee", color="#c62828")
d += Edge(d["mainApp"], d["Security"], "Security Gateway", style="dashed", color="#c62828")

# Additional components
d += Node("K8sCluster", "Kubernetes Cluster", fillcolor="#e1bee7", color="#7b1fa2")
d += Node("DockerCompose", "Docker Compose", fillcolor="#e1bee7", color="#7b1fa2")

# Save
d.render()