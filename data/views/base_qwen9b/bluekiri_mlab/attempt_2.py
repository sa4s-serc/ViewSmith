from diagrams import Diagram, Node, EdgeStyle
from diagrams.onprem.data import MongoDB
from diagrams.onprem.queue import Zookeeper
from diagrams.onprem.web import Nginx
from diagrams.onprem.container import Docker
from diagrams.programming.web import Python, Flask
from diagrams.programming.language import JavaScript
from diagrams.onprem.logging import SMTP
from diagrams.aws.compute import EC2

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
    Dashboard = Flask("Dashboard (Control Plane)", fillcolor="#dae8fc", penwidth=2)
    React_Frontend = JavaScript("React Frontend", fillcolor="#dae8fc", penwidth=2)
    Redis_Cache = Node("Redis (Optional)", shape="box", fillcolor="#fff2cc", penwidth=2)

    # --- Data Plane (Worker) ---
    Worker = Flask("Worker (Data Plane)", fillcolor="#ffffcc", penwidth=2)
    Model_Instance = Node("Model Instance (Memory)", shape="cylinder", fillcolor="#d5e8d4", penwidth=2)

    # --- Data & Coordination Layer ---
    Mongo_Node = MongoDB("MongoDB (Metadata)")
    Mongo_GridFS = Node("MongoDB GridFS (Binary)", shape="box", fillcolor="#f8cecc", penwidth=2)
    Zoo_Node = Zookeeper("Apache Zookeeper")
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
    Dashboard >> Redis_Cache

    # --- Relationships: Dashboard to Data/Coordination ---
    Dashboard >> Mongo_Node
    Dashboard >> Mongo_GridFS
    Dashboard >> Zoo_Node

    # --- Relationships: Worker Internals ---
    Worker >> Model_Instance
    Model_Instance >> Worker[str("Inference Request")]

    # --- Relationships: Worker to Data/Coordination ---
    Worker >> Mongo_Node
    Worker >> Mongo_GridFS
    Worker >> Zoo_Node[str("Watch for Changes / Hot-Swap")]
    Worker >> SMTP_Server[str("Error Alerts")]

    # --- Relationships: Model Lifecycle Data Flow ---
    # Upload Flow
    Dashboard >> Mongo_Node[str("Save Metadata")]
    Dashboard >> Mongo_GridFS[str("Save Binary")]
    
    # Orchestration Flow
    Dashboard >> Zoo_Node[str("Set Active Model")]
    Worker >> Zoo_Node[str("Monitor Active Model")]
    
    # Hot-Swap Flow
    Zoo_Node >> Worker[str("Trigger Reload")]
    Worker >> Worker[str("Load New Model")]

    # --- Styling: Node Customization ---
    Node(
        "Dashboard",
        shape="box",
        fillcolor="#dae8fc",
        penwidth=2,
        fontname="Helvetica"
    )
    
    Node(
        "Worker",
        shape="box",
        fillcolor="#ffffcc",
        penwidth=2,
        fontname="Helvetica"
    )
    
    Node(
        "Nginx",
        shape="box",
        fillcolor="#fffacd",
        penwidth=2,
        fontname="Helvetica"
    )
    
    Node(
        "Zookeeper",
        shape="box",
        fillcolor="#90ee90",
        penwidth=2,
        fontname="Helvetica"
    )
    
    Node(
        "MongoDB",
        shape="box",
        fillcolor="#87ceeb",
        penwidth=2,
        fontname="Helvetica"
    )