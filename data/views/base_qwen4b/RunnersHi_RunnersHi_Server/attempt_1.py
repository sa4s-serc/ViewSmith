from diagrams import Cluster, Diagram, Node
from diagrams.aws.compute import EC2
from diagrams.aws.network import ELB
from diagrams.onprem.database import MySQL
from diagrams.onprem.network import Nginx
from diagrams.programming.language import NodeJS
from diagrams.programming.framework import Express
from diagrams.programming.language import JavaScript
from diagrams.generic.network import Internet

diagram = Diagram("RunnersHi_Server Architecture", show=False)

# Define Components
app_server = Node("RunnersHi_Server (Node.js/Express)", style="shaded", fill="#e6f2ff", size="10,10")
socket_module = Node("modules/socket.js (Game Engine)", style="shaded", fill="#e6f2ff", size="5,5")
jwt_module = Node("modules/jwt.js (Auth)", style="shaded", fill="#e6f2ff", size="3,3")
pool_module = Node("pool.js (DB Connection)", style="shaded", fill="#e6f2ff", size="4,4")
routes_folder = Node("routes/ (Auth, Record, Ranking)", style="shaded", fill="#f0f0f0", size="8,8")
controllers_folder = Node("controllers/ (Auth, Matching, Ranking)", style="shaded", fill="#f0f0f0", size="8,8")
models_folder = Node("models/ (User, Record, Ranking)", style="shaded", fill="#f0f0f0", size="8,8")
db = Node("MySQL Database", style="shaded", fill="#fff2cc", size="8,6")
api_gateway = Node("External Clients (REST)", style="shaded", fill="#ffe6cc", size="8,5")
websocket_client = Node("Mobile/Web Clients (Socket.io)", style="shaded", fill="#d9ead3", size="8,5")
dummy_opponent = Node("Dummy Opponent Logic", style="shaded", fill="#ffcccc", size="3,3")
security_layer = Node("Security Layer (SQL Injection Risk)", style="shaded", fill="#ffcccc", size="3,3")

# Grouping
app_cluster = Cluster("Server Application (Monolithic Node.js)", app_server)
socket_cluster = Cluster("Core Game Logic", socket_module, jwt_module, pool_module)
logic_cluster = Cluster("Business Logic Layer", routes_folder, controllers_folder, models_folder)

# Add Groups to Diagram
diagram += app_cluster
diagram += socket_cluster
diagram += logic_cluster

# Add External Nodes
diagram += [api_gateway, websocket_client, db, dummy_opponent, security_layer]

# Define Connections and Styles
# External to Server
diagram += api_gateway >> app_server, style="dashed", color="blue", label="REST API (HTTP)"
diagram += websocket_client >> app_server, style="dashed", color="green", label="WebSocket (Socket.io)"

# Server Internal: Entry Point to Modules
app_server >> socket_module, style="solid", color="black"
app_server >> routes_folder, style="solid", color="black"

# Internal: Game Engine Details
socket_module >> pool_module, style="dashed", color="orange", label="Uses"
socket_module >> db, style="solid", color="orange", label="Writes Results"
socket_module >> dummy_opponent, style="dotted", color="gray", label="Fallback"
dummy_opponent >> socket_module, style="dotted", color="gray", label="Simulates Match"

# Internal: Routing & Controllers
routes_folder >> controllers_folder, style="solid", color="black"
controllers_folder >> models_folder, style="solid", color="black"

# Internal: Database Layer
pool_module >> db, style="solid", color="orange", label="Connection Pool"
controllers_folder >> models_folder, style="dashed", color="orange", label="Queries (Risk: String Concat)"
models_folder >> db, style="solid", color="orange", label="Data Persistence"

# Security Warning
security_layer >> db, style="dashed", color="red", label="SQL Injection Vulnerability"
security_layer >> models_folder, style="dashed", color="red", label="Affected by String Concat"

diagram.render("view_runners_hi_server.svg")