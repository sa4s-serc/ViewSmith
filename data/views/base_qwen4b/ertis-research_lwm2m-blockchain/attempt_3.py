from diagrams import Cloud, Internet, Server, Database, Box, Arrow, Node, Text, Shape, Rectangle
from diagrams.aws.internet import Internet as AWS_Internet
from diagrams.programming.framework import Spring, Angular, NodeJS, React
from diagrams.programming.framework import LwM2M
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.ibm.blockchain import SmartContract, Blockchain, Ledger
from diagrams.programming.network import DTLS

# Diagram Configuration
diagram = Internet("Hybrid IoT Architecture: LwM2M + Ethereum Ropsten", label="Ertis Research", direction="TB", width=16, height=14, layout="sheet")

# Define Components
# Infrastructure Layer
blockchain_cloud = Internet("Ethereum Ropsten Testnet", fill_color="#D4AF37", border_color="#2c3e50")
k8s_cluster = Cloud("Kubernetes Cluster", fill_color="#3498db", border_color="#2980b9")

# Smart Contracts (Immutable Backend)
smart_contracts = Box("Smart Contracts", fill_color="#fff8e1", border_color="#f57f17")
client_store_contract = Node("ClientStore.sol", fill_color="#ffe0b2", border_color="#ff9800", shape="box")
anomaly_store_contract = Node("AnomalyStore.sol", fill_color="#ffe0b2", border_color="#ff9800", shape="box")
user_store_contract = Node("UserStore.sol", fill_color="#ffe0b2", border_color="#ff9800", shape="box")

# Application Layer
backend_app = Spring("Spring Boot Backend", fill_color="#6f42c1", border_color="#5a3293")
leshan_server = Server("Leshan IoT Server (v1.0.0-M13)", fill_color="#27ae60", border_color="#1e8449")
frontend_app = Angular("Angular UI (v9/v10)", fill_color="#2980b9", border_color="#2c3e50", shape="rounded")
evaluation_notebook = Cloud("Jupyter Notebook", fill_color="#2ecc71", border_color="#27ae60")

# Device Layer
device_sim = Server("IoT Device (Java Client)", fill_color="#95a5a6", border_color="#7f8c8d")

# Security & Integration Components
jwt_service = Box("JWT Authentication (30min)", fill_color="#e8f6f3", border_color="#1abc9c")
anomaly_detect_logic = Box("Anomaly Detection (Thresholds)", fill_color="#fcf3cf", border_color="#f1c40f")
web3j_gateway = Box("Web3j Integration Layer", fill_color="#e74c3c", border_color="#c0392b")

# Define Connections (Edges)
# Blockchain Deployment
deploy_contract = Arrow(blockchain_cloud, smart_contracts, label="Deploy", style="dashed", direction="LR")
deploy_client = Arrow(blockchain_cloud, client_store_contract, label="ClientStore", style="dashed", direction="LR")
deploy_anomaly = Arrow(blockchain_cloud, anomaly_store_contract, label="AnomalyStore", style="dashed", direction="LR")
deploy_user = Arrow(blockchain_cloud, user_store_contract, label="UserStore", style="dashed", direction="LR")
contracts_to_gateway = Arrow(smart_contracts, web3j_gateway, label="Contract Interaction", style="dotted", direction="LR")

# Backend to Blockchain
backend_read = Arrow(backend_app, web3j_gateway, label="Read Client/User", style="dotted")
backend_write = Arrow(backend_app, web3j_gateway, label="Write/Update", style="dotted")
blockchain_to_backend = Arrow(web3j_gateway, backend_app, label="Transaction Result", style="dashed", direction="LR")

# Backend to Smart Contracts Direct (Abstract View)
backend_to_contracts = Arrow(backend_app, smart_contracts, label="Service Layer", style="dotted")
contracts_to_backend_back = Arrow(smart_contracts, backend_app, label="Data Source", style="dotted")
contracts_to_anomaly = Arrow(smart_contracts, anomaly_store_contract, label="Sync Data", style="dashed")

# Device to Backend (LwM2M)
lwm2m_protocol = LwM2M("LwM2M Protocol", direction="LR")
leshan_to_backend = Arrow(leshan_server, backend_app, label="REST API (JSON)", style="solid", direction="LR")
device_to_server = Arrow(device_sim, leshan_server, link=lwm2m_protocol, label="Command/Report", style="solid", direction="LR")

# Device to Blockchain (Bootstrap)
device_bootstrap = Arrow(device_sim, client_store_contract, label="Bootstrap Request (PSK)", style="dashed", direction="LR")

# Backend to Frontend
backend_to_frontend = Arrow(backend_app, frontend_app, label="REST API", style="solid", direction="LR")
frontend_to_backend = Arrow(frontend_app, backend_app, label="HTTP Request", style="solid", direction="LR")
frontend_login = Arrow(frontend_app, backend_app, label="Login (Auth)", style="solid", direction="LR")

# Backend to Frontend (JWT)
jwt_flow = Arrow(frontend_app, jwt_service, label="Store Cookie", style="dashed")
jwt_flow_2 = Arrow(jwt_service, backend_app, label="Validate Token", style="dashed")
jwt_flow_3 = Arrow(jwt_service, frontend_app, label="Session Persistence", style="dashed")

# Backend to Frontend (Anomalies)
frontend_anomaly = Arrow(frontend_app, anomaly_detect_logic, label="Client-side Threshold", style="dashed")
backend_anomaly = Arrow(backend_app, anomaly_detect_logic, label="Process Anomaly", style="dashed")
anomaly_to_blockchain = Arrow(backend_app, anomaly_store_contract, label="Push Anomaly", style="dashed")
anomaly_to_frontend = Arrow(anomaly_detect_logic, frontend_app, label="Display Alert", style="solid")

# Backend to Leshan Server (Security Config)
leshan_config = Arrow(backend_app, leshan_server, label="Configure SecurityStore", style="dotted")

# Evaluation Layer
eval_data_gen = Node("Node.js Simulation", fill_color="#f1c40f", border_color="#f39c12", shape="box")
eval_results = Arrow(eval_data_gen, evaluation_notebook, label="Benchmark Results", style="dotted")
eval_comparison = Arrow(evaluation_notebook, evaluation_notebook, label="Plotly Analysis", style="dashed")

# Metadata Labels
text_metadata = Text("Hybrid Control Plane", fill_color="white", border_color="black", shape="circle", x_offset=-10)
text_security = Text("DTLS + PSK", fill_color="white", border_color="black", shape="circle", x_offset=10)
text_immutability = Text("Tamper-proof Audit", fill_color="white", border_color="black", shape="circle", x_offset=-20)

# Draw Diagram
diagram.blockchain_cloud
diagram.smart_contracts
diagram.client_store_contract
diagram.anomaly_store_contract
diagram.user_store_contract
diagram.web3j_gateway
diagram.backend_app
diagram.leshan_server
diagram.device_sim
diagram.lwm2m_protocol
diagram.frontend_app
diagram.jwt_service
diagram.anomaly_detect_logic
diagram.k8s_cluster
diagram.evaluation_notebook
diagram.deploy_contract
diagram.deploy_client
diagram.deploy_anomaly
diagram.deploy_user
diagram.contracts_to_gateway
diagram.backend_read
diagram.backend_write
diagram.blockchain_to_backend
diagram.backend_to_contracts
diagram.contracts_to_backend_back
diagram.contracts_to_anomaly
diagram.leshan_to_backend
diagram.device_to_server
diagram.device_bootstrap
diagram.backend_to_frontend
diagram.frontend_to_backend
diagram.frontend_login
diagram.jwt_flow
diagram.jwt_flow_2
diagram.jwt_flow_3
diagram.backend_anomaly
diagram.anomaly_to_blockchain
diagram.anomaly_to_frontend
diagram.leshan_config
diagram.eval_data_gen
diagram.eval_results
diagram.eval_comparison
diagram.text_metadata
diagram.text_security
diagram.text_immutability