import diagrams
from diagrams.generic.network import Internet
from diagrams.onprem.network import WebSocket
from diagrams.onprem.network import TCP
from diagrams.generic.network import HTTP
from diagrams.programming.framework import WebServer
from diagrams.programming.framework import Server
from diagrams.programming.language import Python
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Bash
from diagrams.programming.framework import Command
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.generic.os import Linux
from diagrams.generic.device import Laptop
from diagrams.generic.device import Desktop
from diagrams.generic.device import Sensor
from diagrams.onprem.console import Notebook

# Define the clusters
client_layer = "Client & Visualization"
core_layer = "Robotics Core (`robmob`)"
infrastructure_layer = "Infrastructure & Fleet"
hardware_layer = "Hardware & Sensors"

# Define components

# Client Layer
laptop = Laptop("Laptop Client")
cesium_viewer = WebServer("viewer.html (Cesium/Potree)")
web_socket = WebSocket("WebSocket (Bidirectional)")
http_server = HTTP("HTTP Server (Static)")

# Core Layer
python_vm = Server("Robot Daemon (Python)")
kinematics = Process("Kinematics & Control")
icp_mapping = Process("ICP Mapping")
sensor_adapter = Process("Sensor Adapter (Pattern)")
odometry_fusion = Process("Odometry Fusion")
lab_notebook = Notebook("Laboratory Notebook")

# Infrastructure Layer
upstart_service = Process("robot_upstart.sh")
fleet_script = Bash("to_all_robots.sh")
ubuntu_os = Linux("Ubuntu Server")

# Hardware Layer
hokuyo_sensor = Sensor("Hokuyo LiDAR")
ir_sensor = Sensor("Sharp IR Sensors")
kinect_sensor = Sensor("Kinect RGB-D")
imu_sensor = Sensor("L3G4200D IMU")

# Connections

# Client to Visualization
laptop >> cesium_viewer
cesium_viewer >> web_socket
web_socket >> cesium_viewer # Bidirectional for visualization updates

# Client to Core (Control Commands)
laptop >> python_vm
python_vm >> web_socket

# Internal Core Logic Flow
python_vm >> kinematics
kinematics >> odometry_fusion
python_vm >> icp_mapping
python_vm >> sensor_adapter

# Sensor Abstraction to Hardware
sensor_adapter >> hokuyo_sensor
sensor_adapter >> ir_sensor
sensor_adapter >> kinect_sensor
sensor_adapter >> imu_sensor

# Hardware Data to Core
hokuyo_sensor >> python_vm
ir_sensor >> python_vm
kinect_sensor >> python_vm
imu_sensor >> python_vm

# Infrastructure & Deployment
python_vm >> upstart_service
ubuntu_os >> upstart_service
upstart_service >> python_vm

# Fleet Management
python_vm >> fleet_script
fleet_script >> ubuntu_os

# Communication Protocols
python_vm >> web_socket
python_vm >> tcp

# Latency/Performance Indicators for high-frequency data
web_socket >> Decision("High Freq Data (LiDAR/IMU)")
odometry_fusion >> Decision("Low Latency Required")

# Render the diagram
diagram = diagrams.Mermaid()
diagram.title = "davidlandry93_glo4001 - Mobile Robotics & Autonomous Vehicle Suite"
diagram.layout = "layout" # Use layout for box and arrows style

# Add nodes to diagram
diagram.add(laptop)
diagram.add(cesium_viewer)
diagram.add(web_socket)
diagram.add(http_server)
diagram.add(python_vm)
diagram.add(kinematics)
diagram.add(icp_mapping)
diagram.add(sensor_adapter)
diagram.add(odometry_fusion)
diagram.add(lab_notebook)
diagram.add(upstart_service)
diagram.add(fleet_script)
diagram.add(ubuntu_os)
diagram.add(hokuyo_sensor)
diagram.add(ir_sensor)
diagram.add(kinect_sensor)
diagram.add(imu_sensor)

# Define styles for specific nodes (using dot for advanced styling if needed, but mermaid handles basic colors)
# We will define colors in the code generation for clarity if using a custom renderer, but standard mermaid supports text labels well.

# Render
diagram.render("davidlandry93_glo4001_architecture_view.svg")