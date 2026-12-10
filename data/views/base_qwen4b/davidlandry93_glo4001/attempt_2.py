import diagrams
from diagrams.awesome.cloud import AWS
from diagrams.awesome.cloud import Azure
from diagrams.awesome.cloud import GCP
from diagrams.generic.network import Internet
from diagrams.onprem.network import WebSocket
from diagrams.onprem.network import TCP
from diagrams.generic.network import HTTP
from diagrams.generic.network import HTTPS
from diagrams.generic.network import Latency
from diagrams.programming.framework import WebServer
from diagrams.programming.language import Python
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Bash
from diagrams.programming.language import Cpp
from diagrams.programming.framework import Command
from diagrams.generic.device import VirtualMachine
from diagrams.generic.device import Laptop
from diagrams.generic.os import Ubuntu
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.awesome.robotics import Kobuki
from diagrams.awesome.robotics import LiDAR
from diagrams.awesome.robotics import IMU
from diagrams.awesome.robotics import DepthCamera
from diagrams.awesome.robotics import SharpIR

# Define the main clusters to represent the Polyglot Architecture
robot_logic_cluster = "Python Core (robmob)"
visualization_cluster = "Web Visualization (Cesium/Potree)"
fleet_cluster = "Fleet Management & Infrastructure"
hardware_cluster = "Hardware & Sensors"

# Define styles for nodes
# Python: Core control logic
# JavaScript: Visualization layer
# Bash/Linux: Infrastructure
# Hardware: Physical components

# Define the diagram
diagram = diagrams.Mermaid()

# Add title for clarity
diagram.title = "davidlandry93_glo4001 - Mobile Robotics & Autonomous Vehicle Suite"

# --- 1. Client & Visualization Layer ---
client_laptop = Laptop("Laptop Client")
cesium_viewer = WebServer("Cesium Viewer (viewer.html)")
potree_renderer = Process("Potree/Three.js (WebGL)")
web_worker = Process("Web Worker (C++ WASM)")
cesium_core = Process("Cesium Core (Minified JS)")
web_socket = WebSocket("WebSocket (Bidirectional)")
tcp_port = TCP("TCP Port 8888")

# --- 2. Robotics Core (robmob) ---
robot_daemon = VirtualMachine("Robot Daemon (Python)")
robot_core = Process("robmob.py (State/Control)")
kinematics = Process("Kinematics & Trapezoidal Profiles")
icp_module = Process("ICP Mapping (robmob)")
sensor_adapter = Process("Sensor Adapter (robmob)")
odometry_fusion = Process("Odometry Fusion")
fleet_script = Bash("scripts/to_all_robots.sh")
upstart_service = Process("robot_upstart.sh")

# --- 3. Hardware Layer ---
kobuki_robot = Kobuki("Kobuki Robot")
hokuyo_lidar = LiDAR("Hokuyo LiDAR")
sharpir_sensors = SharpIR("Sharp IR Sensors")
kinect_cam = DepthCamera("Kinect RGB-D")
imu_sensor = IMU("L3G4200D IMU")

# --- 4. Infrastructure ---
linux_os = Ubuntu("Ubuntu Server")
local_network = Internet("Local Network")

# --- Connections: Client to Server ---
client_laptop >> web_socket
web_socket >> tcp_port

# --- Connections: Visualization to Core ---
# Note: In this architecture, the viewer runs on the client but communicates with the daemon.
# However, the Cesium core logic described is bundled/compiled for performance within the browser or via WASM,
# but the data flow described (WebSocket) is Client <-> Server.
# Let's model the WebSocket as the primary bridge.
web_socket >> cesium_viewer
web_socket >> robot_daemon

# --- Connections: Server Internal Logic ---
# Command Pattern & Workflow
robot_daemon >> robot_core
robot_core >> kinematics
kinematics >> odometry_fusion
robot_daemon >> icp_module
robot_daemon >> sensor_adapter

# Sensor Abstraction to Hardware
sensor_adapter >> hokuyo_lidar
sensor_adapter >> sharpir_sensors
sensor_adapter >> kinect_cam
sensor_adapter >> imu_sensor

# Hardware to Robot Core (Data Flow)
hokuyo_lidar >> robot_daemon
sharpir_sensors >> robot_daemon
kinect_cam >> robot_daemon
imu_sensor >> robot_daemon

# --- Connections: Infrastructure & Management ---
# Fleet Management
robot_daemon >> fleet_script
fleet_script >> linux_os
linux_os >> upstart_service
upstart_service >> robot_daemon

# Communication Protocols
robot_daemon >> web_socket
robot_daemon >> tcp_port

# Latency indicators for high-frequency data
web_socket >> Latency
odometry_fusion >> Latency

# Render the diagram
diagram.render("architecture_view.svg")