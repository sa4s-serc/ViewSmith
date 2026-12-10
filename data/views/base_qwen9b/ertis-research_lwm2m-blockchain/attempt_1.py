from diagrams import Diagram, Cluster
from diagrams.aws.blockchain import Blockchain
from diagrams.aws.network import Gateway, ClientVpn
from diagrams.programming.framework import Spring, Angular
from diagrams.programming.language import Java, TypeScript
from diagrams.generic import Server, Database, Api
from diagrams.aws.iot import Greengrass
from diagrams.onprem.security import Firewall, CertManager
from diagrams.onprem.network import Coap
from diagrams.onprem.monitoring import Grafana
from diagrams.k8s.controlplane import APIServer

with Diagram("LwM2M over Blockchain Architecture", show=False):
    
    with Cluster("Client Layer"):
        lwm2m_client = Server("LwM2M Client", shape="padlock")
        
    with Cluster("Network & Security"):
        internet = Api("Internet")
        dtls_tunnel = Firewall("TLS/DTLS Tunnel")
        
    with Cluster("LwM2M Service Layer"):
        bootstrap_server = Server("Bootstrap Server", shape="server")
        lwm2m_server = Server("LwM2M Server", shape="server")
        
    with Cluster("Application & Backend"):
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
        
    # Client connects to Bootstrap and LwM2M Server
    lwm2m_client >> dtls_tunnel >> bootstrap_server
    lwm2m_client >> dtls_tunnel >> lwm2m_server
    
    # Bootstrap Server reads from Blockchain
    bootstrap_server << client_store
    bootstrap_server << user_store
    
    # LwM2M Server authenticates via Blockchain
    lwm2m_server << user_store
    
    # LwM2M Server talks to Backend
    lwm2m_server >> backend_api
    backend_api >> lwm2m_server
    
    # Backend interacts with Blockchain
    backend_api << client_store
    backend_api << user_store
    backend_api << anomaly_store
    
    # Backend converts data types
    backend_api >> converter
    converter >> backend_api
    
    # Anomaly Detection Flow
    admin_app >> backend_api
    anomaly_app >> backend_api
    
    # Data Retrieval
    admin_app << client_store
    admin_app << anomaly_store
    anomaly_app << anomaly_store
    
    # Visualization
    grafana << admin_app
    grafana << backend_api