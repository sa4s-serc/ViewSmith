from diagrams import Diagram, Cluster
from diagrams.programming.framework import Spring, Angular
from diagrams.programming.language import Java
from diagrams.generic import Server, Database, Api
from diagrams.aws.blockchain import Blockchain
from diagrams.generic.network import Internet
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import Coap
from diagrams.onprem.monitoring import Grafana
from diagrams.k8s.controlplane import APIServer
from diagrams.aws.general import Client

with Diagram("LwM2M over Blockchain Architecture", show=False):
    
    with Cluster("IoT Client Layer"):
        lwm2m_client = Client("LwM2M Client", shape="lock")
        
    with Cluster("Communication & Security"):
        internet = Internet("Internet / CoAP")
        coap_tunnel = Firewall("CoAP/DTLS Tunnel")
        
    with Cluster("LwM2M Service Layer"):
        bootstrap_server = Server("Bootstrap Server")
        lwm2m_server = Server("LwM2M Server")
        
    with Cluster("Application Layer"):
        with Cluster("Spring Boot Backend"):
            backend_api = Api("REST API Proxy")
            blockchain_service = Server("BlockchainService")
            converter = Server("Converter Utils")
            
        with Cluster("Angular Frontend"):
            admin_app = Angular("Admin App")
            anomaly_app = Angular("Anomaly Monitor")
            
    with Cluster("Blockchain Layer - Ethereum Ropsten"):
        client_store = Blockchain("ClientStore.sol")
        user_store = Blockchain("UserStore.sol")
        anomaly_store = Blockchain("AnomalyStore.sol")
        
    with Cluster("Monitoring & Visualization"):
        grafana = Grafana("Grafana Dashboard")
        
    # Client connects to Bootstrap and LwM2M Server via secure tunnel
    lwm2m_client >> coap_tunnel >> bootstrap_server
    lwm2m_client >> coap_tunnel >> lwm2m_server
    
    # Blockchain Interaction: Bootstrap reads credentials
    bootstrap_server << client_store
    bootstrap_server << user_store
    
    # Blockchain Interaction: LwM2M Server authenticates client
    lwm2m_server << user_store
    
    # LwM2M Server communicates with Backend for logic and anomaly handling
    lwm2m_server >> backend_api
    lwm2m_server << backend_api
    
    # Backend interacts with Blockchain for data management
    backend_api << client_store
    backend_api << user_store
    backend_api << anomaly_store
    
    # Backend uses Converter for Solidity data encoding
    backend_api >> converter
    converter >> backend_api
    
    # Frontend applications interact with Backend
    admin_app >> backend_api
    anomaly_app >> backend_api
    
    # Data Retrieval Flows
    admin_app << client_store
    admin_app << anomaly_store
    anomaly_app << anomaly_store
    
    # Visualization
    grafana << admin_app
    grafana << backend_api