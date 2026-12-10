from diagrams import Diagram, Container, Cloud, EdgeStyle
from diagrams.onprem.data import MongoDB, Zookeeper
from diagrams.onprem.web import Nginx, React
from diagrams.onprem.compute import Docker
from diagrams.programming.web import Python, Flask
from diagrams.programming.language import JavaScript
from diagrams.onprem.logging import SMTP
from diagrams import Graph
from diagrams import RelationLine

with Diagram("Bluekiri MLab Architecture", show=False, direction="TB"):
    # --- Users & Clients ---
    Client = Client("User/Admin") >> Client("External Client")
    
    # --- Edge Styling ---
    edge_style = EdgeStyle(
        style="dashed"
    )
    
    # --- Infrastructure Layer ---
    Network = Cloud("Network")
    Nginx_Proxy = Nginx("Nginx Reverse Proxy")
    Docker_Stack = Container("Docker Orchestrator")
    
    Dashboard = React("Dashboard (Control Plane)")
    Worker = Flask("Worker (Data Plane)")
    
    # --- Data & Coordination Layer ---
    Mongo_Node = MongoDB("MongoDB")
    Mongo_GridFS = MongoDB("MongoDB GridFS (Binary)")
    Zoo_Node = Zookeeper("Apache Zookeeper")
    
    # --- Relationships ---
    # Client Traffic
    Client << Nginx_Proxy
    Client >> Worker
    
    # Nginx Routing
    Nginx_Proxy >> Dashboard
    Nginx_Proxy >> Worker
    
    # Containerization
    Dashboard << Docker_Stack
    Worker << Docker_Stack
    
    # Internal Services
    Dashboard >> Mongo_Node
    Worker >> Mongo_Node
    Worker >> Mongo_GridFS
    
    # Zookeeper Coordination
    Dashboard >> Zoo_Node
    Worker >> Zoo_Node
    Worker >> SMTP("SMTP (Error Alerts)")
    
    # Data Flow for Model Lifecycle
    Dashboard >> Mongo_Node[str("Upload Metadata")]
    Dashboard >> Mongo_GridFS[str("Upload Binary")]
    Dashboard >> Zoo_Node[str("Set Active Model")]
    Worker >> Zoo_Node[str("Watch for Changes")]
    Worker >> Worker[str("Hot-Swap Model")]
    
    # Styling
    Node(
        "Dashboard",
        shape="box",
        fillcolor="#f0f8ff",
        penwidth=2,
    )
    
    Node(
        "Worker",
        shape="box",
        fillcolor="#e6e6fa",
        penwidth=2,
    )
    
    Node(
        "Nginx",
        shape="box",
        fillcolor="#fffacd",
        penwidth=2,
    )
    
    Node(
        "Zookeeper",
        shape="box",
        fillcolor="#90ee90",
        penwidth=2,
    )
    
    Node(
        "MongoDB",
        shape="box",
        fillcolor="#87ceeb",
        penwidth=2,
    )