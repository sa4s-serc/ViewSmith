from diagrams import C4, Container, Component, System
from diagrams.aws.iot import IotCoffeePot, IotCentralApplications, IotShadow
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.aws.blockchain import Blockchain
from diagrams.onprem.queue import Rabbitmq
from diagrams.programming.flowchart import StartEnd, Decision, Process
from diagrams.general import Generic

# Define the diagram using C4 context for a container-centric view
diagram = C4("Flash Home Architecture", scale=1.5)

# === Containers (Deployments) ===
# Infrastructure Layer: Orchestrates the IRI node (Coordinator, Spammer, Explorer)
infrastructure_container = Container("infrastructure", "IRI Infrastructure Layer", fillColor="#e0e0e0", borderColor="#808080")
diagram += infrastructure_container("IRI Infrastructure Layer", "Orchestrates IRI Coordinator, Spammer, and Explorer")

# Infrastructure Components
diagram += infrastructure_container("Coordinator", "IOTA Coordinator", fillColor="#f0f0f0", borderColor="#000000")
diagram += infrastructure_container("Spammer", "IOTA Spammer", fillColor="#f0f0f0", borderColor="#000000")
diagram += infrastructure_container("Explorer", "IOTA Explorer", fillColor="#f0f0f0", borderColor="#000000")

# Core Logic Container: The Coffee Client
logic_container = Container("logic", "Coffee Client (Coffee Machine)", fillColor="#ffe0b2", borderColor="#ff6f00")
diagram += logic_container("Coffee Client", "Python Microservice", "Orchestrates flash channel logic, signs transactions, and manages session keys")

# User Interface Container: Home Assistant
ui_container = Container("ui", "Home Assistant (Control Plane)", fillColor="#bbdefb", borderColor="#1976d2")
diagram += ui_container("Home Assistant", "State-Driven UI & MQTT Broker", "Monitors state, manages visibility, and acts as security gatekeeper")

# IoT Device Container: Coffee Machine
device_container = Container("device", "Coffee Machine Device", fillColor="#c8e6c9", borderColor="#2e7d32")
diagram += device_container("Coffee Machine", "IoT Sensor & Actuator", "Triggers events via MQTT and receives state updates")

# Blockchain Container: Flash Server / Network
blockchain_container = Container("blockchain", "Flash Network / Flash Server", fillColor="#ffebee", borderColor="#c62828")
diagram += blockchain_container("Flash Network", "IOTA Flash Channel Consensus", "Handles multisignature bundles and consensus")

# === Systems (Logical Contexts) ===

# 1. Core Logic System
core_logic_system = System("core_logic", "Python Client", "Handles flash channel lifecycle and cryptographic signing")
diagram += core_logic_system("client.py", "Main Application Logic", "Reads config, listens for MQTT, signs multisig bundles")

# 2. UI System
ui_system = System("ui_system", "Home Assistant Custom Components", "Manages state-driven visibility and UI rendering")
diagram += ui_system("iota.py & listener.py", "Custom Components", "Queries IRI node, listens to state, renders UI")

# 3. IoT Device System
iot_system = System("iot_system", "IoT Device", "Acts as the physical controller for the coffee machine")
diagram += iot_system("coffee_bot.py", "Device Controller", "Sends commands, publishes status")

# 4. Blockchain System
blockchain_system = System("blockchain_system", "IOTA Flash Channel", "Consensus and transaction execution")
diagram += blockchain_system("Flash Bundle", "Multisig Transaction", "Executes payment if all parties sign")

# === Connections & Relationships ===

# 1. Infrastructure Layer
diagram += infrastructure_container("Coordinator", "Blockchain System", "Validates and adds blocks")
diagram += infrastructure_container("Spammer", "Blockchain System", "Ensures chain propagation")
diagram += infrastructure_container("Explorer", "Blockchain System", "Provides UI linking to explorer")

# 2. IoT Communication (MQTT) - Bidirectional
# Coffee Machine <-> Home Assistant
diagram += device_container("State Updates", "IoT System", "Publishes device state")
diagram += device_container("Commands", "IoT System", "Receives commands")
diagram += iot_system("State Updates", "UI System", "Subscribes to /coffee/state")
diagram += iot_system("Commands", "UI System", "Processes /coffee/make")

# 3. Application Logic (Client) <-> Blockchain (Flash Server)
diagram += core_logic_system("Multisig Request", "Blockchain System", "Requests bundle creation")
diagram += core_logic_system("Signature", "Blockchain System", "Locally signs bundle")
diagram += core_logic_system("Broadcast", "Blockchain System", "Publishes transaction hash")

# 4. Application Logic (Client) <-> Home Assistant
diagram += core_logic_system("Status Update", "UI System", "Publishes transaction hashes to Home Assistant")
diagram += ui_system("Balance Query", "Blockchain System", "Queries IRI node for balance via iota.py")
diagram += ui_system("State Check", "Core Logic System", "Checks channel state before allowing UI actions")

# 5. Business Flow (High-level arrows)
diagram += StartEnd("System Init", "Core Logic System", "Initializes Flash Channel")
diagram += Process("Funding", "Core Logic System", "Transfers 0.3 M-IOTA to provider")
diagram += Process("Payment", "Core Logic System", "Executes /coffee/make command")
diagram += Decision("FUNDING?", "UI System", "Hides UI scripts if true, shows if false")
diagram += Process("Closing", "Core Logic System", "Closes channel when balance exhausted")

# Render the diagram
diagram.render("flash_home_architecture.png")