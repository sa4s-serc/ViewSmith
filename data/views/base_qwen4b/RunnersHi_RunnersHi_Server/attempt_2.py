from diagrams import Diagram, Node, Cluster, EdgeStyle
from diagrams.programming.language import NodeJS, JavaScript
from diagrams.programming.framework import Express, SocketIO
from diagrams.onprem.network import Nginx
from diagrams.onprem.database import MySQL
from diagrams.onprem.database import Redis
from diagrams.onprem.network import WebSocket, HTTP
from diagrams.programming.framework import MVC

diagram = Diagram("RunnersHi_Server Architecture - Hybrid Data Flow", show=False)

# Define Components
client = Node("Client (Mobile/Web)", style="rounded", fill="#e1f5fe")
app_server = Node("RunnersHi_Server (Node.js/Express)", style="shaded", fill="#bbdefb", size="12,10")
nginx = Node("Nginx (Reverse Proxy)", style="rounded", fill="#fff9c4", size="6,6")
socket_module = Node("modules/socket.js (Game Engine)", style="shaded", fill="#fff3e0", size="8,8")
auth_module = Node("modules/authController.js", style="rounded", fill="#f3e5f5", size="6,6")
jwt_module = Node("modules/jwt.js (Token Handler)", style="rounded", fill="#e0f7fa", size="5,5")
routes_folder = Node("routes/ (API Endpoints)", style="rounded", fill="#f1f8e9", size="6,6")
controllers_folder = Node("controllers/ (Business Logic)", style="rounded", fill="#f1f8e9", size="6,6")
models_folder = Node("models/ (Data Access)", style="rounded", fill="#f1f8e9", size="6,6")
pool_module = Node("pool.js (DB Abstraction)", style="rounded", fill="#f1f8e9", size="5,5")
mysql_db = Node("MySQL Database", style="shaded", fill="#c8e6c9", size="10,8")
redis_cache = Node("Redis (Session Cache)", style="rounded", fill="#fff3e0", size="6,6")
dummy_opponent = Node("Dummy Opponent Logic", style="rounded", fill="#ffe0b2", size="6,6")
security_alert = Node("SQL Injection Risk", style="shaded", fill="#ffcdd2", size="6,6", fontcolor="black")

# Grouping
server_cluster = Cluster("Server Application (Monolithic Node.js)", app_server)
logic_cluster = Cluster("Business Logic Layer", routes_folder, controllers_folder, models_folder)
engine_cluster = Cluster("Real-time Game Engine", socket_module, auth_module, jwt_module)

# Add Groups to Diagram
diagram += server_cluster
diagram += logic_cluster
diagram += engine_cluster
diagram += client
diagram += nginx
diagram += mysql_db
diagram += redis_cache
diagram += dummy_opponent
diagram += security_alert

# Define Connections and Styles
# External to Server
client >> nginx, style="dashed", color="blue", label="HTTPS"
nginx >> app_server, style="dashed", color="blue", label="Reverse Proxy"

# REST API (HTTP) Flow
nginx >> routes_folder, style="dashed", color="blue", label="REST API"
routes_folder >> controllers_folder, style="solid", color="blue", label="Route Handler"
controllers_folder >> models_folder, style="solid", color="blue", label="Controller"
models_folder >> pool_module, style="solid", color="blue", label="Query Execution"
pool_module >> mysql_db, style="solid", color="blue", label="Persistent Query"

# WebSocket (Socket.io) Flow
client >> nginx, style="dashed", color="green", label="WebSocket Upgrade"
nginx >> app_server, style="dashed", color="green", label="WebSocket Handler"
app_server >> socket_module, style="solid", color="green", label="Game Loop"
socket_module >> client, style="dashed", color="green", label="Real-time Stream"
socket_module >> redis_cache, style="dashed", color="green", label="Session Mgmt"

# Dummy Opponent Logic
socket_module >> dummy_opponent, style="dashed", color="orange", label="Fallback Match"
dummy_opponent >> socket_module, style="dashed", color="orange", label="Simulate Match"

# Security Vulnerability (SQL Injection)
models_folder >> security_alert, style="dashed", color="red", label="String Concat"
security_alert >> mysql_db, style="dashed", color="red", label="Vulnerable to SQLi"

# MVC Pattern Indication
diagram += MVC("MVC Pattern", app_server, logic_cluster, models_folder, style="ellipse", fill="#f5f5f5")

diagram.render("view_runners_hi_server.svg")