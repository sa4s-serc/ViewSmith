from diagrams import *
from diagrams.onprem.network import MQTT
from diagrams.onprem.iot import IoTDevice
from diagrams.onprem.network import HTTP
from diagrams.onprem.network import Serial
from diagrams.onprem.network import WiFi
from diagrams.onprem.iot import IoTGateway
from diagrams.onprem.network import RemoteAccess
from diagrams.onprem.network import Serial
from diagrams.onprem.network import MQTT
from diagrams.onprem.network import MQTT
from diagrams.onprem.network import MQTT
from diagrams.onprem.network import MQTT

# Define the architecture components
Microcontroller = IoTDevice("ESP8266 WEMOS D1 Mini", "generic.os.LinuxGeneral", shape="box", color="lightblue")
GeigerMuller = Box("Geiger-Mueller Tube", 5, 5, color="lightgreen", style="filled")
PowerSupply = Box("12V to 5V DC-DC", 3, 3, color="orange", style="filled")
WiFiModule = WiFi("WiFi Module", 2, 2, color="cyan", shape="router")
MQTTBroker = MQTT("HiveMQ Broker", 5, 5, shape="cloud", color="lightblue")
NodeRED = Box("Node-RED Dashboard", 4, 4, color="purple", style="filled")
GMC_MAP = Box("GMC.MAP Platform", 5, 5, color="green", shape="server", style="filled")
LocalLogger = Box("SPI Logger", 3, 3, color="brown", style="filled")
DebugTerminal = Serial("Serial Monitor", 2, 2, shape="terminal")

# Draw the diagram
graph = Graph("IoT Radiation Monitoring System Architecture", direction="TB")

# Add nodes to the graph
graph.add(Microcontroller, label="Microcontroller")
graph.add(GeigerMuller, label="Sensor")
graph.add(PowerSupply, label="Power")
graph.add(WiFiModule, label="Network")
graph.add(MQTTBroker, label="MQTT Broker")
graph.add(NodeRED, label="Visualization")
graph.add(GMC_MAP, label="GIS Platform")
graph.add(LocalLogger, label="Local Storage")
graph.add(DebugTerminal, label="Debug")

# Define connections and styles
# Connectivity: WiFi connects Microcontroller to MQTT Broker
graph.add_link(Microcontroller, WiFiModule, label="WiFi", style="solid")
graph.add_link(WiFiModule, MQTTBroker, label="MQTT Client", style="dashed")

# Communication: Microcontroller sends data to MQTT Broker
graph.add_link(Microcontroller, MQTTBroker, label="Publish CPM", style="arrow", color="black")

# Communication: MQTT Broker sends data to Node-RED
graph.add_link(MQTTBroker, NodeRED, label="Subscribe", style="dotted", color="darkblue")

# Communication: Node-RED sends data to GMC.MAP
graph.add_link(NodeRED, GMC_MAP, label="GMC.MAP API", style="solid", color="darkgreen")

# Communication: Microcontroller logs data locally
graph.add_link(Microcontroller, LocalLogger, label="SPI", style="dashed", color="darkred")

# Communication: Debugging connection
graph.add_link(Microcontroller, DebugTerminal, label="UART", style="dotted", color="darkgray")

# Safety and Isolation: High voltage isolation
graph.add_note(Microcontroller, "380V Isolation", pos="left", pos2="left", color="red")

# Interrupt-driven sensing logic annotation
graph.add_annotation(Microcontroller, "Interrupt-Driven Pulse Counting", pos="right", pos2="right", color="darkblue", style="italic")

# Render the diagram
graph.render("IoT_Radiation_Architecture")