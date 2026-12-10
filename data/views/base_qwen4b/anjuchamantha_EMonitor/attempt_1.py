from diagrams import Cluster, Cloud, Database, Note, Box, Edge, Graph, Node, Style
from diagrams.aws.iot import IotThing
from diagrams.aws.network import PrivateSubnet, PublicSubnet, Internet
from diagrams.azure.compute import AppServices
from diagrams.onprem.logging import Graylog
from diagrams.programming.framework import Flask
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.language import Cpp
from diagrams.programming.language import Python
from diagrams.programming.framework import ChartJs
from diagrams.programming.framework import W3C
from diagrams.programming.flowchart import Process, Decision

# Define the architecture components
device = IotThing("ESP32 Device", label="Edge Layer", style="rounded")
sensors = Box("Sensors", label="DHT11/BMP180/LDR", style="rounded", fill_color="lightblue")
buffer = Box("FIFO Buffer", label="Data Buffering", style="rounded", fill_color="lightgreen")
alert = Note("SMTP Alert", label="Threshold Breach (>40°C)", fill_color="lightyellow", font_color="black")

server = AppServices("Python Backend", label="Server Layer", style="rounded", fill_color="#5e81ac")
database = PostgreSQL("PostgreSQL", label="DB (Local/RDS)", style="rounded", fill_color="#4c8bbf")

frontend = Cluster("Web Dashboard", label="Presentation Layer", fill_color="white")
charts = Node("Chart.js", label="Trend Analysis", style="rounded", fill_color="lightgreen")
ui_display = Node("Live Widget", label="Real-time Status", style="rounded", fill_color="lightblue")

# Define connections and flows
device -> buffer: "POST /data"
device -> alert: "Trigger Email"
device -> server: "HTTP POST (CAP XML)"
server -> database: "Insert Record"
server -> frontend: "Serve Static Files & JSON"
frontend -> charts: "Render Data"
frontend -> ui_display: "Show Live Values"

# Style the main graph
G = Graph("EMonitor Architecture: Three-Tier IoT System", direction="TB")

# Add nodes
G += device
G += sensors
G += buffer
G += alert
G += server
G += database
G += frontend
G += charts
G += ui_display

# Add edges with labels
G += Edge(device, buffer, "Data Buffering")
G += Edge(device, alert, "Alert Trigger")
G += Edge(device, server, "CAP XML Payload")
G += Edge(buffer, device, "Re-queue Failed")
G += Edge(server, database, "SQL Insert")
G += Edge(server, frontend, "Serving API/UI")
G += Edge(frontend, charts, "Dynamic Update")
G += Edge(frontend, ui_display, "UI Rendering")

# Add notes for high-level logic
G += Note(device, "Sense -> Calc Stats -> Buffer/Send")
G += Note(buffer, "FIFO Queue Management")
G += Note(server, "Parse -> Validate -> Persist")
G += Note(frontend, "Chart.js Visualization")

# Add style instructions
G.set_node_style("device", fill_color="lightgray")
G.set_node_style("server", fill_color="#5e81ac")
G.set_node_style("database", fill_color="#4c8bbf")