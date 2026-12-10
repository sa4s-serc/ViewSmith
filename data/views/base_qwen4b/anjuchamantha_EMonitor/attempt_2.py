from diagrams import Cluster, Box, Edge, Graph, Node, Style
from diagrams.programming.framework import Flask
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.language import Cpp
from diagrams.programming.language import Python

# Define Edge styles for clarity
edge_style = {
    "device_to_server": "dashed",  # Indirect communication via buffer
    "server_to_db": "solid",
    "server_to_frontend": "solid"
}

# Define the architecture components
edge_device = Box("ESP32 Device", label="Edge Layer (Firmware)\n(Sensors: DHT11, BMP180, LDR)\n(Logic: Main Loop, Stats, Buffer)", style="rounded", fill_color="#90caf9")
sensors = Box("Sensors", label="Hardware Sensors", style="rounded", fill_color="#bbdefb")
buffer = Box("FIFO Buffer", label="Data Buffer Queue\n(Re-queue on Fail)", style="rounded", fill_color="#c8e6c9")
alert = Box("Alert System", label="SMTP Client\n(Threshold: >40°C)", style="rounded", fill_color="#fff9c4")
server = Cluster("Python Backend", label="Server Layer (Flask)\n(API, DB, Logging)", fill_color="#ffffff")
database = Box("PostgreSQL", label="Database (Local/RDS)", style="rounded", fill_color="#81d4fa")
frontend = Cluster("Web Dashboard", label="Presentation Layer\n(HTML/CSS/JS/Chart.js)", fill_color="#ffffff")
charts = Box("Chart.js", label="Trend Analysis", style="rounded", fill_color="#e1bee7")
ui_widget = Box("Live Widget", label="Real-time Status", style="rounded", fill_color="#e1bee7")

# Define connections and flows
# Edge Layer Internal Flows
edge_device -> sensors: "Read GPIO/I2C"
sensors -> buffer: "Data Acquisition"
buffer -> edge_device: "Buffer Management"
edge_device -> alert: "Check Thresholds"
alert -> edge_device: "Send Email"
edge_device -> buffer: "Push to Queue (Connectivity Loss)"
buffer -> edge_device: "Re-queue Failed"
edge_device -> server: "POST /data (CAP XML)"
buffer -> edge_device: "Retry Send"

# Server Layer Internal Flows
server -> database: "Store Records"
server -> frontend: "Serve API/UI"

# Frontend Flows
frontend -> charts: "Render Data"
frontend -> ui_widget: "Display Status"

# Create the graph
G = Graph("EMonitor Architecture: Three-Tier IoT System", direction="TB")

# Add nodes
G += edge_device
G += sensors
G += buffer
G += alert
G += server
G += database
G += frontend
G += charts
G += ui_widget

# Add edges with labels
G += Edge(edge_device, sensors, "Read Sensors")
G += Edge(sensors, buffer, "Data Acquisition")
G += Edge(buffer, edge_device, "Buffer Management")
G += Edge(edge_device, alert, "Threshold Check")
G += Edge(alert, edge_device, "Send Alert")
G += Edge(edge_device, buffer, "Push to Queue")
G += Edge(buffer, edge_device, "Re-queue Failed")
G += Edge(edge_device, server, "POST /data (CAP XML)")
G += Edge(buffer, edge_device, "Retry Send")
G += Edge(server, database, "Store Records")
G += Edge(server, frontend, "Serve API/UI")
G += Edge(frontend, charts, "Render Data")
G += Edge(frontend, ui_widget, "Display Status")