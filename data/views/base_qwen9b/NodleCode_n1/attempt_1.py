from diagrams import Block, Cloud, Edge, System, SubSystem
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.mobile import APIGateway
from diagrams.onprem.iot import Device
from diagrams.onprem.network import HTTP, MQTT
from diagrams.programming.framework import Flask
from diagrams.programming.language import Python
from diagrams import Graph

# Define the architecture theme and colors
graph = Graph()

# Define the "Edge" Layer (Hardware & Firmware)
edge_layer = SubSystem("Edge Layer", style="filllightgray")
with edge_layer:
    da14531 = EC2("Dialog DA14531 SoC", style="fillorange")
    spi_flash = Device("Macronix MX25V25F Flash", style="fillblue")
    power_mgmt = Block("Power Mgmt", style="fillyellow")
    antenna = Block("U.FL / Embedded Ant", style="fillgreen")

    # Internal Hardware Connections
    da14531 >> spi_flash
    da14531 >> power_mgmt
    da14531 >> antenna
    power_mgmt >> da14531

# Define the "Middleware" Layer (Mobile App)
middleware_layer = SubSystem("Middleware", style="filllightblue")
with middleware_layer:
    mobile_app = EC2("Nodle Mobile App", style="fillpurple")
    beacon_detector = Block("Beacon Detector Service", style="fillindigo")
    user_device = Device("User Smartphone", style="fillred")

    user_device >> beacon_detector
    beacon_detector >> mobile_app

# Define the "Cloud" Layer (Nodle Infrastructure)
cloud_layer = SubSystem("Cloud Layer", style="filllightgreen")
with cloud_layer:
    cloud_api = APIGateway("Cloud API Gateway", style="filldarkgreen")
    telemetry_db = EC2("Nodle Cloud Telemetry DB", style="fillteal")
    fleet_mgt = Flask("Fleet Management Service", style="fillcyan")
    nodle_cloud = Cloud("Nodle IoT Ecosystem", style="filllightgreen")

    cloud_api >> telemetry_db
    fleet_mgt << cloud_api
    nodle_cloud >> cloud_api

# Define the "Local Aggregation" Layer (Python Utilities)
local_layer = SubSystem("Local Aggregation", style="filllightyellow")
with local_layer:
    python_util = Python("getBeaconInformation.py", style="fillorange")
    debug_console = Block("Serial Debug Output", style="fillgray")

    python_util >> debug_console

# Define Connectivity between layers
# Edge to Cloud
edge_to_cloud = Edge("Nodle Cloud API", style="filldarkblue")
da14531 >> edge_to_cloud >> cloud_api

# Middleware to Cloud
middleware_to_cloud = Edge("Beacon Events", style="filldarkpurple")
mobile_app >> middleware_to_cloud >> cloud_api

# Local to Cloud (Query)
local_to_cloud = Edge("REST Query", style="filldarkorange")
python_util << local_to_cloud << fleet_mgt

# Local Debug Output
local_debug = Edge("UART/Serial", style="fillgray")
da14531 >> local_debug >> debug_console

# Apply Graph Styling and Layout
graph.show()