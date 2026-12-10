from diagrams import Diagram, Cluster, SubGraph
from diagrams.programming.framework import SpringBoot, Angular
from diagrams.programming.language import Java, JavaScript
from diagrams.aws.blockchain import Blockchain
from diagrams.onprem.network import Coap, Tls
from diagrams.onprem.security import Firewall
from diagrams.generic import Server, Database, Cloud
from diagrams.k8s.controlplane import APIServer
from diagrams.generic.network import Internet

with Diagram("LwM2M over Blockchain Architecture", show=False, directions="TB", ratio="compress"):
    
    # Cloud Layer
    with Cluster("Cloud & Blockchain Layer", shape="hexagon"):
        with Cluster("Ethereum Ropsten Testnet"):
            client_store = Blockchain("ClientStore.sol", shape="box")
            user_store = Blockchain("UserStore.sol", shape="box")
            anomaly_store = Blockchain("AnomalyStore.sol", shape="box")
        
        with Cluster("Spring Boot Backend"):
            rest_api = Api("REST API Proxy", shape="box")
            blockchain_service = Server("BlockchainService", shape="box")
            converter = Server("Converter Utils", shape="box")
        
        with Cluster("Angular Frontend"):
            admin_app = Angular("MainAppFrontEnd", shape="box")
            anomaly_app = Angular("AnomalyDetectionApp", shape="box")

    # Communication Layer
    with Cluster("Communication & Security Layer"):
        internet = Internet("Internet / CoAP")
        coap_tunnel = Tls("CoAP/DTLS Tunnel", shape="box")
        
    # Client Layer
    with Cluster("IoT Client Layer"):
        lwm2m_client = Client("LwM2M Client", shape="lock")

    # LwM2M Service Layer
    with Cluster("LwM2M Service Layer"):
        bootstrap_server = Server("Leshan Bootstrap Server", shape="box")
        lwm2m_server = Server("Leshan Server", shape="box")

    # Connections
    # Client Layer to Communication
    lwm2m_client >> coap_tunnel
    
    # Communication to Service Layer
    coap_tunnel >> bootstrap_server
    coap_tunnel >> lwm2m_server
    
    # Blockchain Interaction: Bootstrap reads credentials
    bootstrap_server << client_store
    bootstrap_server << user_store
    
    # Blockchain Interaction: LwM2M Server authenticates client
    lwm2m_server << user_store
    
    # LwM2M Server communicates with Backend for logic and anomaly handling
    lwm2m_server >> rest_api
    lwm2m_server << rest_api
    
    # Backend interacts with Blockchain for data management
    rest_api << client_store
    rest_api << user_store
    rest_api << anomaly_store
    
    # Backend uses Converter for Solidity data encoding
    rest_api >> converter
    converter >> rest_api
    
    # Frontend applications interact with Backend
    admin_app >> rest_api
    anomaly_app >> rest_api
    
    # Data Retrieval Flows
    admin_app << client_store
    admin_app << anomaly_store
    anomaly_app << anomaly_store

    # Styling
    client_store.__setattr__("color", "#FF9900")
    user_store.__setattr__("color", "#FF9900")
    anomaly_store.__setattr__("color", "#FF9900")
    rest_api.__setattr__("color", "#4CAF50")
    blockchain_service.__setattr__("color", "#4CAF50")
    converter.__setattr__("color", "#4CAF50")
    admin_app.__setattr__("color", "#2196F3")
    anomaly_app.__setattr__("color", "#2196F3")
    lwm2m_client.__setattr__("color", "#9C27B0")
    bootstrap_server.__setattr__("color", "#607D8B")
    lwm2m_server.__setattr__("color", "#607D8B")
    internet.__setattr__("color", "#9E9E9E")
    coap_tunnel.__setattr__("color", "#E91E63")