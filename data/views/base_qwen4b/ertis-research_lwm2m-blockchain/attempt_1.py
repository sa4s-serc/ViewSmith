from diagrams import Cloud, Cloud, Internet, Internet, Server, Database, Box, Arrow, Node, Text, Shape, Rectangle
from diagrams.aws.internet import Internet
from diagrams.aws.internet import Internet
from diagrams.programming.framework import Spring
from diagrams.programming.framework import Angular
from diagrams.programming.framework import NodeJS
from diagrams.programming.language import Java
from diagrams.gcp.blockchain import Blockchain
from diagrams.ibm.blockchain import SmartContract
from diagrams.programming.framework import LwM2M
from diagrams.programming.framework import DTLS
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision

# Define components
blockchain_cl = Cloud("Ethereum Ropsten", shape="cloud", fill_color="#f0d0b0")
smart_contracts = Box("Smart Contracts", fill_color="#e0f0e0")
client_store = Node("ClientStore.sol", shape="box", fill_color="#d0e0d0")
anomaly_store = Node("AnomalyStore.sol", shape="box", fill_color="#d0e0d0")
user_store = Node("UserStore.sol", shape="box", fill_color="#d0e0d0")
backend_app = Cloud("Spring Boot Backend", shape="cloud", fill_color="#f0f0d0")
leshan_server = Server("Leshan Server", fill_color="#e0d0f0")
frontend_app = Cloud("Angular UI", shape="cloud", fill_color="#d0f0f0")
sim_client = Server("IoT Device (Java)", fill_color="#f0e0d0")
jwt_auth = Box("JWT Authentication", fill_color="#d0e0e0")
anomaly_detect = Box("Anomaly Detection Logic", fill_color="#e0e0d0")

# Define connections
blockchain_conns = Arrow(blockchain_cl, smart_contracts, label="Deployed Contracts")
contracts_to_backend = Arrow(smart_contracts, backend_app, label="API Gateway")
backend_to_blockchain = Arrow(backend_app, smart_contracts, label="Read/Write")
leshan_to_backend = Arrow(leshan_server, backend_app, label="REST API")
frontend_to_backend = Arrow(frontend_app, backend_app, label="REST API")
backend_to_frontend = Arrow(backend_app, frontend_app, label="JSON Response")
jwt_to_frontend = Arrow(backend_app, frontend_app, label="JWT Token")
jwt_to_backend = Arrow(frontend_app, backend_app, label="JWT Validation")
anomaly_to_backend = Arrow(leshan_server, backend_app, label="Sensor Data")
anomaly_to_blockchain = Arrow(backend_app, anomaly_store, label="Store Anomaly")
client_to_blockchain = Arrow(sim_client, client_store, label="Bootstrap Request")
client_to_leshan = Arrow(sim_client, leshan_server, label="DTLS Connection")
client_to_backend = Arrow(sim_client, backend_app, label="Command/Report")

# Draw diagram
Internet("Hybrid IoT Architecture: LwM2M + Blockchain", label="Ertis Research", direction="TB", legend=True, width=14, height=14)
blockchain_cl
blockchain_conns
smart_contracts
contracts_to_backend
backend_app
leshan_server
leshan_to_backend
frontend_app
frontend_to_backend
jwt_auth
jwt_to_frontend
jwt_to_backend
anomaly_detect
anomaly_to_backend
anomaly_to_blockchain
sim_client
client_to_blockchain
client_to_leshan
client_to_backend