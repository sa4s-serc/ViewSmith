from diagrams import Diagram, Cloud, SubSystem, Node, Service
from diagrams.aws.compute import EC2
from diagrams.onprem.container import Docker
from diagrams.programming.language import Python
from diagrams.programming.framework import Flask, FastAPI
from diagrams.onprem.iot import Device
from diagrams.onprem.network import HTTP, RESTAPI
from diagrams.generic.os import Android
from diagrams import Box
from typing import List

# Initialize the diagram
graph = Diagram(
    name="NodleCode_n1 Architectural View",
    direction="TB",
    stylesheet={
        "Hardware": "fill=white,stroke=black,stroke_width=2",
        "Firmware": "fill=lightblue,stroke=black,stroke_width=1",
        "Middleware": "fill=lightgreen,stroke=black,stroke_width=1",
        "Cloud": "fill=lightyellow,stroke=black,stroke_width=1",
        "Aggregation": "fill=pink,stroke=black,stroke_width=1",
        "Connection": "fill=white,stroke=black,stroke_width=0.5,color=gray"
    },
    show_labels=True,
    show_attrs=True
)

# Define Subsystems
# 1. Edge Layer (Hardware & Firmware)
edge_layer = SubSystem("Edge Layer (Hardware & Firmware)", style="fill=lightgray", border=2)

# 2. Middleware Layer (Mobile App)
middleware_layer = SubSystem("Middleware (Mobile App)", style="fill=lightblue", border=2)

# 3. Cloud Layer (Nodle Infrastructure)
cloud_layer = SubSystem("Cloud Layer (Nodle Ecosystem)", style="fill=lightgreen", border=2)

# 4. Local Aggregation Layer (Python Utilities)
local_layer = SubSystem("Local Aggregation (Python Utilities)", style="fill=pink", border=2)

# --- Node Definitions ---

# Edge Layer Components
da14531 = Node("Dialog DA14531 SoC", class_name="Hardware", shape="server", style="fill=white")
spi_flash = Node("Macronix MX25V25F SPI Flash", class_name="Hardware", shape="database", style="fill=white")
antenna = Node("Embedded Antenna / U.FL", class_name="Hardware", shape="database", style="fill=white")
power_mgmt = Node("DCDC Boost Converter", class_name="Hardware", shape="database", style="fill=white")
firmware = Node("ibeacon.c (Nordic SDK)", class_name="Firmware", shape="database", style="fill=lightblue")

# Middleware Layer Components
user_smartphone = Node("User Smartphone", class_name="Middleware", shape="mobile", style="fill=lightgreen")
nodle_app = Node("Nodle Mobile App", class_name="Middleware", shape="mobile", style="fill=lightgreen")
beacon_detector = Node("Beacon Detector Service", class_name="Middleware", shape="mobile", style="fill=lightgreen")

# Cloud Layer Components
cloud_api = Node("Nodle Cloud API", class_name="Cloud", shape="mobile", style="fill=lightyellow")
telemetry_db = Node("Telemetry DB (Time/Location)", class_name="Cloud", shape="database", style="fill=lightyellow")
fleet_mgmt = Node("Fleet Management Service", class_name="Cloud", shape="mobile", style="fill=lightyellow")
cloud_ec2 = EC2("Nodle Cloud Infrastructure", class_name="Cloud", style="fill=lightyellow")

# Local Aggregation Layer Components
python_util = Node("getBeaconInformation.py", class_name="Aggregation", shape="file", style="fill=pink")
debug_console = Node("Serial Debug / UART", class_name="Aggregation", shape="file", style="fill=pink")

# --- Connections & Interactions ---

# Edge Layer Internal Architecture
with edge_layer:
    # Hardware connectivity
    da14531 >> spi_flash
    da14531 >> antenna
    da14531 >> power_mgmt
    power_mgmt >> da14531
    
    # Firmware running on Hardware
    firmware >> da14531
    
    # Internal Data Flow (Beacon Logic)
    firmware >> spi_flash

# Middleware Layer
with middleware_layer:
    user_smartphone >> nodle_app
    nodle_app >> beacon_detector

# Cloud Layer
with cloud_layer:
    cloud_api >> telemetry_db
    fleet_mgmt << telemetry_db
    fleet_mgmt >> cloud_api
    cloud_ec2 >> cloud_api

# Global Connections between Layers

# 1. Edge to Cloud (Beacon Detection Reporting)
# The app detects beacons and sends data to the cloud
beacon_events = HTTP("Beacon Scan Events (HTTP/MQTT)")
nodle_app >> beacon_events >> cloud_api

# 2. Edge to Middleware (Signal Transmission)
# The radio signal itself (conceptual link)
da14531 >> beacon_events

# 3. Local Aggregation to Cloud (Query)
# Python utility queries the cloud for telemetry
query_db = RESTAPI("Cloud API Query")
python_util << query_db << fleet_mgmt

# 4. Local Debug (UART)
# Python utility reads from serial console (simulated or real connection to device)
uart_debug = HTTP("UART Debug Stream")
debug_console << uart_debug
# Note: In reality, UART is physical, but for diagram abstracting to 'Serial Output'
# we show the Python utility processing the stream
python_util << debug_console

# --- Styling & Layout ---

# Grouping
graph.to_subsystem(edge_layer, "Edge Layer")
graph.to_subsystem(middleware_layer, "Middleware")
graph.to_subsystem(cloud_layer, "Cloud Layer")
graph.to_subsystem(local_layer, "Local Aggregation")

# Show the graph
graph.show()