from diagrams import Cluster, Box, Edge, Graph, Node, Style
from diagrams.programming.framework import Flask
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.language import Cpp
from diagrams.programming.language import Python
from diagrams.programming.language import XML
from diagrams.programming.framework import HTML

# Define styles
style_rounded = Style(style="rounded", fill_color="#e0e0e0")
style_blue = Style(fill_color="#42a5f5", color="#ffffff")
style_green = Style(fill_color="#66bb6a", color="#ffffff")
style_orange = Style(fill_color="#ffa726", color="#ffffff")

# Define Edge styles
edge_dashed = Style(dashed=True, color="#666666", penwidth=2)
edge_solid = Style(dashed=False, color="#333333", penwidth=1.5)

# Define components
edge_device = Box("ESP32 Device", 
    label="Edge Layer (Firmware)\n[DHT11, BMP180, LDR]\n[Buffer Queue]\n[SMTP Alert]",
    style=style_rounded,
    font_name="Arial")

sensors = Box("Sensors", 
    label="DHT11\nBMP180\nLDR",
    style=style_blue)

buffer = Box("FIFO Buffer", 
    label="Data Buffer Queue\n(Re-queue on Fail)",
    style=style_green)

alert_system = Box("Alert System", 
    label="SMTP Client\n(Threshold: >40°C)",
    style=style_orange)

server = Cluster("Python Backend", 
    label="Server Layer (Flask)\n[POST /data XML]\n[Validation]\n[Persistence]",
    style=style_rounded,
    font_name="Arial")

database = Cluster("PostgreSQL", 
    label="Database\n[sensor_data table]\n[Mean & SD Storage]",
    style=style_rounded,
    fill_color="#bbdefb")

frontend = Cluster("Web Dashboard", 
    label="Presentation Layer\n[HTML/CSS/JS]\n[Chart.js]\n[Live Widget]",
    style=style_rounded,
    fill_color="#c8e6c9")

chart_widget = Box("Chart.js Graphs", 
    label="Trend Analysis",
    style=style_blue)

ui_widget = Box("Live Widget", 
    label="Real-time Status",
    style=style_orange)

# Define Graph
G = Graph("EMonitor: Three-Tier IoT Architecture", direction="TB")

# Add Nodes
G += edge_device
G += sensors
G += buffer
G += alert_system
G += server
G += database
G += frontend
G += chart_widget
G += ui_widget
G += XML()
G += HTML()

# Define Connections and Flows
# Edge Layer Internal Flows
G += Edge(sensors, edge_device, label="Read GPIO/I2C", style=edge_solid)
G += Edge(edge_device, sensors, label="Process Data", style=edge_solid)
G += Edge(edge_device, buffer, label="Push Data", style=edge_solid)
G += Edge(buffer, edge_device, label="Re-queue Failed", style=edge_dashed)
G += Edge(edge_device, alert_system, label="Threshold Check", style=edge_solid)
G += Edge(alert_system, edge_device, label="Send Email", style=edge_solid)

# Edge to Server Flow
G += Edge(edge_device, server, label="POST /data (CAP XML)", style=edge_solid)

# Server to Database Flow
G += Edge(server, database, label="Insert Records", style=edge_solid)

# Server to Frontend Flow
G += Edge(server, frontend, label="Serve API/UI", style=edge_solid)

# Frontend Internal Flows
G += Edge(frontend, chart_widget, label="Render Data", style=edge_solid)
G += Edge(frontend, ui_widget, label="Display Status", style=edge_solid)

# Render the graph
G.render("emonitor_architecture_view")