from diagrams import Block, Cluster, Diagram, Entity, User
from diagrams.onprem.security import Guardduty, Firewall, CertificateManager
from diagrams.onprem.network import VPC, LoadBalancer
from diagrams.onprem.database import Database, Redis
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.onprem.queue import Kafka
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.place import Datacenter
from diagrams import Graph

# Initialize the diagram
with Diagram("2WAY_Design: Trusted Network Data Exchange", show=False, direction="TB"):

    # Define Blocks for logical grouping
    trust_boundary = Block("Trusted Network Model", color="lightblue", style="bold")
    identity_layer = Block("Identity & Resolution", color="lightgreen", style="bold")
    security_layer = Block("Security & Privacy", color="lightyellow", style="bold")
    data_exchange_layer = Block("Data Exchange", color="lightpink", style="bold")
    infrastructure = Block("Infrastructure", color="lightgray", style="bold")

    # Define Nodes/Entities
    # Users/Nodes
    trusted_node_1 = Entity("Trusted Node 1", color="blue", shape="box")
    trusted_node_2 = Entity("Trusted Node 2", color="blue", shape="box")
    trusted_node_3 = Entity("Trusted Node 3", color="blue", shape="box")

    # Identity Components
    identifi_logic = Entity("Identifi Logic (Inherited)", color="darkgreen", shape="database")
    private_resolver = Entity("Private Resolver", color="green", shape="cylinder")
    authentication_service = Entity("Authentication Service", color="darkgreen", shape="box")

    # Security Components
    encryption_module = Entity("Encryption Engine", color="orange", shape="box")
    zero_knowledge_proof = Entity("ZK-Proofs (Private)", color="orange", shape="database")
    firewall = Firewall()
    certificate_manager = CertificateManager()

    # Data Exchange Components
    document_store = Entity("Secure Document Store", color="red", shape="cylinder")
    api_gateway = FastAPI("Private API Gateway")
    data_pipeline = Entity("Encrypted Data Pipeline", color="purple", shape="box")

    # Infrastructure Components
    vpc = VPC()
    load_balancer = LoadBalancer()
    kafka_cluster = Kafka()
    redis_cache = Redis()
    database_secure = Database()
    monitoring = Prometheus()

    # Grouping
    with trust_boundary:
        with Cluster("Identity & Access Layer"):
            identifi_logic
            private_resolver
            authentication_service
            
            # Internal connections
            identifi_logic >> private_resolver
            private_resolver -- authentication_service

        with Cluster("Security & Privacy Layer"):
            firewall
            certificate_manager
            encryption_module
            zero_knowledge_proof

        with Cluster("Data Exchange Layer"):
            api_gateway
            document_store
            data_pipeline

        with Cluster("Trusted Nodes"):
            trusted_node_1
            trusted_node_2
            trusted_node_3

        # Infrastructure Supporting Layer
        with Cluster("Underlying Infrastructure"):
            vpc
            load_balancer
            kafka_cluster
            redis_cache
            database_secure
            monitoring

    # Connecting Layers
    # Nodes connect to the network and API
    trusted_node_1 <== api_gateway
    trusted_node_2 <== api_gateway
    trusted_node_3 <== api_gateway

    # API Gateway interacts with Identity and Security
    api_gateway >> authentication_service
    api_gateway >> encryption_module
    api_gateway >> zero_knowledge_proof

    # Security Layer protects the Data Store
    encryption_module >> document_store
    zero_knowledge_proof >> document_store
    firewall >> api_gateway
    certificate_manager >> api_gateway

    # Data Exchange Flow
    document_store >> data_pipeline
    data_pipeline >> trusted_node_1
    data_pipeline >> trusted_node_2
    data_pipeline >> trusted_node_3

    # Infrastructure Support
    api_gateway >> load_balancer
    load_balancer >> vpc
    data_pipeline >> kafka_cluster
    api_gateway >> redis_cache
    monitoring >> api_gateway
    monitoring >> document_store

    # Styling
    trusted_node_1.label = "Trusted Node 1\n(Authenticated)"
    trusted_node_2.label = "Trusted Node 2\n(Authenticated)"
    trusted_node_3.label = "Trusted Node 3\n(Authenticated)"
    identifi_logic.label = "Identifi\nLogic (Private)"
    document_store.label = "Secure\nDocument Store"
    encryption_module.label = "Encryption\nEngine"
    zero_knowledge_proof.label = "ZK-Proofs\n(Private)"
    api_gateway.label = "Private API\nGateway"
    data_pipeline.label = "Encrypted\nPipeline"
    
    # Add Note about Document-First Approach
    note = Graph().subgraph("Note")
    note.add_node("Text", text="This architecture represents the conceptual framework.\nDetailed specs reside in external Whitepaper/Wiki.\nImplementation to be added in near future.")

    # Layout hints
    trusted_node_1.to_back()
    trusted_node_2.to_back()
    trusted_node_3.to_back()