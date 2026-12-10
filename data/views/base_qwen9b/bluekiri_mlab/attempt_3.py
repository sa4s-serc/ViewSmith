from diagrams import Diagram, Node, EdgeStyle
from diagrams.onprem.data import MongoDB
from diagrams.onprem.queue import Zookeeper
from diagrams.onprem.web import Nginx
from diagrams.onprem.container import Docker
from diagrams.programming.web import Python, Flask
from diagrams.programming.language import JavaScript
from diagrams.onprem.network import SMTP
from diagrams.onprem.security import LDAP

with Diagram("Bluekiri MLab Architecture", show=False, direction="TB", ratio="compress"):
    # --- Styling ---
    edge_style = EdgeStyle(
        style="dashed"
    )

    # --- Clients ---
    User_Admin = Node("User/Admin", shape="box", fillcolor="#ffcccb", penwidth=2)
    External_Client = Node("External Client", shape="box", fillcolor="#ffcccb", penwidth=2)

    # --- Infrastructure & Edge ---
    Nginx_Proxy = Nginx("Nginx Reverse Proxy")
    Docker_Stack = Docker("Docker Orchestrator")

    # --- Control Plane (Dashboard) ---
    Dashboard = Flask("Dashboard (React/Redux)", fillcolor="#dae8fc", penwidth=2)
    React_Frontend = JavaScript("React Frontend")
    Mongo_Metadata = MongoDB("MongoDB (Metadata & Users)")
    Mongo_GridFS = Node("MongoDB GridFS (Binary Blobs)", shape="box", fillcolor="#f8cecc", penwidth=2)

    # --- Data Plane (Worker) ---
    Worker = Flask("Worker (Python/Falcon)", fillcolor="#ffffcc", penwidth=2)
    Model_Instance = Node("Model Instance (In-Memory)", shape="cylinder", fillcolor="#d5e8d4", penwidth=2)

    # --- Coordination & Auth ---
    Zoo_Node = Zookeeper("Apache Zookeeper (Coordination)")
    LDAP_Server = LDAP("LDAP (Auth)")
    SMTP_Server = SMTP("SMTP (Alerts)")

    # --- Relationships: Clients to Infrastructure ---
    User_Admin >> Nginx_Proxy
    External_Client >> Nginx_Proxy

    # --- Relationships: Nginx Routing ---
    Nginx_Proxy >> Dashboard
    Nginx_Proxy >> Worker

    # --- Relationships: Containerization ---
    Dashboard << Docker_Stack
    Worker << Docker_Stack

    # --- Relationships: Dashboard Internals ---
    Dashboard >> React_Frontend
    Dashboard >> Mongo_Metadata
    Dashboard >> Mongo_GridFS
    Dashboard >> Zoo_Node
    Dashboard >> LDAP_Server

    # --- Relationships: Worker Internals ---
    Worker >> Model_Instance
    Model_Instance >> Worker[str("Execute Inference")]

    # --- Relationships: Worker to Data/Coordination ---
    Worker >> Mongo_Metadata
    Worker >> Mongo_GridFS
    Worker >> Zoo_Node
    Worker >> LDAP_Server
    Worker >> SMTP_Server[str("Error Alerts")]

    # --- Relationships: Model Lifecycle Data Flow ---
    # Upload Flow
    Dashboard >> Mongo_Metadata[str("Save Metadata")]
    Dashboard >> Mongo_GridFS[str("Save Binary")]
    
    # Orchestration Flow
    Dashboard >> Zoo_Node[str("Set Active Model")]
    Worker >> Zoo_Node[str("Monitor Active Model")]
    
    # Hot-Swap Flow
    Zoo_Node >> Worker[str("Trigger Reload")]
    Worker >> Worker[str("Load New Model")]