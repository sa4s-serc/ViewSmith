from diagrams import Diagram, Cluster, Node
from diagrams.onprem.security import Guardduty, Firewall
from diagrams.onprem.network import VPC
from diagrams.onprem.database import Database
from diagrams.generic.place import Datacenter
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI
from diagrams.onprem.queue import Kafka

# Initialize the diagram with a description highlighting the "Trusted Network Model"
with Diagram("2WAY_Design: Trusted Private Data Exchange", show=False, direction="TB"):

    # Define logical layers using Clusters
    with Cluster("Trusted Network Model"):
        
        # --- Identity & Resolution Layer ---
        # Inherits logic from 'identifi' but restricts to private resolution
        with Cluster("Identity & Resolution (Private)"):
            identifi_logic = Node("Identifi Logic (Inherited)", _type="box", fillcolor="lightgreen", style="filled")
            private_resolver = Node("Private Resolver", _type="cylinder", fillcolor="green", style="filled")
            auth_service = Node("Authentication Service", _type="box", fillcolor="lightgreen", style="filled")
            
            # Internal Identity Flow
            identifi_logic >> private_resolver
            private_resolver -- auth_service
            identifi_logic.label = "Entity Resolution\n(Private Context)"

        # --- Security & Privacy Layer ---
        # Specialized for data exchange among trusted parties
        with Cluster("Security & Privacy Layer"):
            firewall = Firewall()
            encryption_engine = Node("Encryption Engine", _type="box", fillcolor="orange", style="filled")
            zk_proofs = Node("ZK-Proofs (Private)", _type="database", fillcolor="lightorange", style="filled")
            
            # Security components protecting the exchange
            firewall >> encryption_engine
            encryption_engine >> zk_proofs

        # --- Data Exchange Layer ---
        # The core functionality: secure transfer of private data
        with Cluster("Secure Data Exchange"):
            api_gateway = FastAPI("Private API Gateway")
            doc_store = Node("Secure Document Store", _type="cylinder", fillcolor="red", style="filled")
            data_pipeline = Node("Encrypted Data Pipeline", _type="box", fillcolor="purple", style="filled")
            
            # Data flow: API Gateway -> Encryption -> Document Store -> Pipeline -> Nodes
            api_gateway >> encryption_engine
            encryption_engine >> doc_store
            doc_store >> data_pipeline

        # --- Trusted Participants ---
        # The authenticated nodes that make up the trusted loop
        with Cluster("Authenticated Trusted Nodes"):
            node_1 = Node("Trusted Node 1", _type="box", fillcolor="blue", style="filled")
            node_2 = Node("Trusted Node 2", _type="box", fillcolor="blue", style="filled")
            node_3 = Node("Trusted Node 3", _type="box", fillcolor="blue", style="filled")
            
            # Nodes connect to the exchange pipeline
            data_pipeline >> node_1
            data_pipeline >> node_2
            data_pipeline >> node_3

    # --- Infrastructure Layer ---
    # Supporting the architecture
    with Cluster("Underlying Infrastructure"):
        vpc = VPC()
        kafka_cluster = Kafka()
        database_secure = Database()
        monitoring = Node("Monitoring & Logging", _type="box", fillcolor="gray", style="filled")
        
        # Infrastructure connections
        api_gateway >> vpc
        data_pipeline >> kafka_cluster
        api_gateway >> database_secure
        monitoring >> api_gateway

    # --- Document-First Approach Note ---
    # As per the summary, the repo is a blueprint
    note = Node("Architectural Note", _type="note", fillcolor="white", style="dashed")
    note.label = """Design-Driven Development:
- Concrete examples to be added in the near future.
- Detailed specs reside in external Whitepaper/Wiki.
- Repository serves as legal/entry-point anchor."""
    
    # Place the note outside the main trust boundary cluster but connected to the logic
    note >> identifi_logic

    # Explicit connections for clarity
    api_gateway.label = "Private API Gateway"
    doc_store.label = "Secure Document Store"
    data_pipeline.label = "Encrypted Pipeline"