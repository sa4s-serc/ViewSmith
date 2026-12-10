from diagrams import CLD, Cloud
from diagrams.aws.general import Client, Server, Internet, InternetGateway
from diagrams.azure.iot import IotHub, IotCentralApplications
from diagrams.onprem.queue import Rabbitmq
from diagrams.programming.framework import FastAPI
from diagrams.aws.iot import IotCoffeePot, IotShadow, IotDeviceGateway
from diagrams.aws.blockchain import Blockchain
from diagrams.programming.flowchart import StartEnd, Decision, Process
from diagrams.general import Generic

# Define the diagram instance
diagram = CLD("Flash Home Architecture", scale=1.5)

# Add Start node
diagram += StartEnd("System Init")

# Add Core Components
diagram += Client("Coffee Client")
diagram += FastAPI("Home Assistant (Controller)")
diagram += IotHub("IOT Hub (MQTT Broker)")
diagram += Rabbitmq("MQTT Broker")
diagram += IotCoffeePot("Coffee Machine Device")
diagram += IotShadow("Flash Server (Shadow)")
diagram += Blockchain("IOTA Private Testnet")
diagram += Generic("Coordinator Node")
diagram += Generic("Spammer Node")
diagram += Generic("Explorer Node")

# Add Internet Gateway for external access (if applicable)
diagram += InternetGateway("Internet Gateway")

# Add Custom State Listener Component (represented as a specialized client)
diagram += Client("State Listener")

# Define Connections and Flows

# 1. Coffee Machine -> Home Assistant (MQTT)
diagram += IotCoffeePot(" --> ", IotHub("State Updates", style="dashed"))
diagram += IotCoffeePot(" --> ", IotHub("Commands", style="dashed"))

# 2. Home Assistant -> Coffee Machine (via MQTT)
diagram += IotHub("Commands", IotCoffeePot("State Updates", style="dashed"))

# 3. Home Assistant <-> Flash Server (HTTP/JSON-RPC)
diagram += IotHub(" --> ", IotShadow("Request", style="dashed"))
diagram += IotShadow("Response", IotHub("State Updates", style="dashed"))

# 4. Coffee Client <-> Flash Server (Internal Logic)
diagram += FastAPI("Internal Logic", IotShadow("Multisig Request", style="dashed"))

# 5. Blockchain Layer
# Flash Server / Client -> Blockchain
diagram += IotShadow(" --> ", Blockchain("Transaction Broadcast", style="dashed"))
diagram += IotShadow(" --> ", Generic("Coordinator", style="dashed"))

# 6. Infrastructure Layer (IRI Nodes)
# Blockchain represents the cluster of IRI nodes
diagram += Blockchain(" --> ", Generic("Spammer", style="dashed"))
diagram += Blockchain(" --> ", Generic("Explorer", style="dashed"))

# 7. State Machine Logic (Decision Process)
# Represented as a flow within the Home Assistant logic
diagram += FastAPI("Check State", Decision("FUNDING?", style="dashed"))
diagram += IotHub("Hide Interface", FastAPI("Show Interface", style="dashed"))

# 8. Internet Connection
diagram += IotCoffeePot(" --> ", Internet("Home Network", style="dashed"))
diagram += InternetGateway(" --> ", IotHub("External Access", style="dashed"))

# Render the diagram
diagram.render("flash_home_architecture.png")