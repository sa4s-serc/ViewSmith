from diagrams import Cloud, Internet, Server, Database, Box, Arrow, Node, Text, Shape, Rectangle
from diagrams.aws.internet import Internet
from diagrams.programming.framework import Spring
from diagrams.programming.framework import Angular
from diagrams.programming.framework import NodeJS
from diagrams.programming.language import Java
from diagrams.aws.internet import Internet
from diagrams.gcp.blockchain import Blockchain
from diagrams.ibm.blockchain import SmartContract
from diagrams.programming.framework import LwM2M
from diagrams.programming.framework import DTLS
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision

# Define components
blockchain_cloud = Internet("Ethereum Ropsten Testnet", color="#000000")
smart_contracts = Box("Smart Contracts", fill_color="#e0f0e0", border_color="#333333")
client_store = Node("ClientStore.sol", shape="box", fill_color="#d0e0d0")
anomaly_store = Node("AnomalyStore.sol", shape="box", fill_color="#d0e0d0")
user_store = Node("UserStore.sol", shape="box", fill_color="#d0e0d0")
backend_app = Cloud("Spring Boot Backend", color="#f0f0f0", fill_color="#ffffff", border_color="#333333")
leshan_server = Server("Leshan IoT Server", color="#c0392b")
frontend_app = Cloud("Angular UI", color="#2980b9")
sim_client = Server("IoT Device (Java Client)", color="#7f8c8d")
jwt_auth = Box("JWT Authentication", fill_color="#d0e0e0")
anomaly_detect = Box("Anomaly Detection Logic", fill_color="#e0e0d0")

# Define connections
blockchain_conns = Arrow(blockchain_cloud, smart_contracts, label="Deployed Contracts", style="dashed")
contracts_to_backend = Arrow(smart_contracts, backend_app, label="API Gateway", style="dotted")
backend_to_blockchain = Arrow(backend_app, smart_contracts, label="Read/Write", style="dotted")
leshan_to_backend = Arrow(leshan_server, backend_app, label="REST API", style="solid")
frontend_to_backend = Arrow(frontend_app, backend_app, label="REST API", style="solid")
backend_to_frontend = Arrow(backend_app, frontend_app, label="JSON Response", style="dashed")
jwt_to_frontend = Arrow(backend_app, frontend_app, label="JWT Token", style="dotted")
jwt_to_backend = Arrow(frontend_app, backend_app, label="JWT Validation", style="dotted")
anomaly_to_backend = Arrow(leshan_server, backend_app, label="Sensor Data", style="solid")
anomaly_to_blockchain = Arrow(backend_app, anomaly_store, label="Store Anomaly", style="dashed")
client_to_blockchain = Arrow(sim_client, client_store, label="Bootstrap Request", style="dashed")
client_to_leshan = Arrow(sim_client, leshan_server, label="DTLS Connection", style="solid")
client_to_backend = Arrow(sim_client, backend_app, label="Command/Report", style="solid")

# Draw diagram
Internet("Hybrid IoT Architecture: LwM2M + Blockchain", label="Ertis Research", direction="TB", legend=True, width=14, height=14)
blockchain_cloud
smart_contracts
client_store
anomaly_store
user_store
backend_app
leshan_server
leshan_to_backend
frontend_app
frontend_to_backend
jwt_auth
anomaly_detect
sim_client
blockchain_conns
contracts_to_backend
backend_to_blockchain
leshan_to_backend
frontend_to_backend
jwt_to_frontend
jwt_to_backend
anomaly_to_backend
anomaly_to_blockchain
client_to_blockchain
client_to_leshan
client_to_backend