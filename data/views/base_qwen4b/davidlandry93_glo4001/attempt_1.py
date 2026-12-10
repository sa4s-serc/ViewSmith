import diagrams
from diagrams import Cluster, Cloud, Shape
from diagrams.aws.iot import IotDevice, IotCore, IotTopic, IotShadow
from diagrams.generic.programming import Python, JavaScript, Bash, Linux
from diagrams.generic.network import WebSocket
from diagrams.programming.flowchart import Decision, Process
from diagrams.onprem.monitoring import Prometheus
from diagrams.generic.network import TCP
from diagrams.programming.framework import Command
from diagrams.programming.language import Cpp, Javascript
from diagrams.gcp.ml import Potree
from diagrams.generic.device import Robot
from diagrams.onprem.queue import Celery
from diagrams.generic.network import HTTP

# Define the main clusters
robot_control_cluster = Cluster("Python Core: robmob", "Python", "JavaScript", "C++")
client_cluster = Cluster("Client & Visualization", "JavaScript", "HTML5")
infrastructure_cluster = Cluster("Infrastructure & Fleet", "Linux", "Bash", "Upstart")
hardware_cluster = Cluster("Hardware Stack", "Robot", "Sharp IR", "Hokuyo", "Kinect", "L3G4200D")
backend_cluster = Cluster("Backend Services", "WebSocket", "TCP")

# Define nodes
robot_core = Shape("Robot", "Python", "robmob/robot.py")
kinematics = Shape("Kinematics & Control", "Python", "robmob/kinematics.py")
icp_module = Shape("ICP Mapping", "Python", "robmob/icp.py")
sensor_abstraction = Shape("Sensor Abstraction (Adapter)", "Python", "robmob/sensors.py")
odometry_fusion = Shape("Odometry Fusion", "Python", "robmob/odometry.py")
fleet_management = Shape("Fleet Management", "Bash", "scripts/to_all_robots.sh")
deployment_service = Shape("Deployment Service", "Bash", "server/robot_upstart.sh")
cesium_engine = Shape("Cesium Engine", "JavaScript", "viewer.html")
potree_viewer = Shape("Potree Viewer", "WebGL", "point_cloud/viewer.html")
web_socket = Shape("WebSocket", "Bidirectional", "Communication")
tcp_server = Shape("TCP Server", "TCP", "Communication")
web_worker = Shape("Web Worker", "C++", "WASM")
linux_os = Cloud("Linux OS", "Ubuntu 20.04")
hardware_unit = Robot("Kobuki Robot")

# Draw connections
# Client to Backend
web_socket << cesium_engine
web_socket << tcp_server
cesium_engine >> IotTopic >> web_socket
tcp_server >> robot_core

# Robot Core Internal Logic
robot_core >> kinematics
kinematics >> odometry_fusion
robot_core >> icp_module
robot_core >> sensor_abstraction

# Sensor Abstraction to Hardware
sensor_abstraction >> Sharp_IR
sensor_abstraction >> Hokuyo
sensor_abstraction >> Kinect
sensor_abstraction >> L3G4200D
sensor_abstraction >> hardware_unit

# Hardware to Robot Core (Feedback)
Sharp_IR >> robot_core
Hokuyo >> robot_core
Kinect >> robot_core
L3G4200D >> robot_core

# Robot Core to Hardware Execution
robot_core >> hardware_unit

# Infrastructure and Deployment
robot_core >> fleet_management
fleet_management >> linux_os
linux_os >> deployment_service
deployment_service >> robot_core

# Web Workers and Performance
kinematics >> web_worker
potree_viewer >> web_worker

# Documentation and Labs reference (Visual only)
lab_notebook = Shape("Laboratory 0-7", "Jupyter")
lab_notebook >> robot_core

# Final Diagram Assembly
diagram = diagrams.Mermaid()

diagram += robot_control_cluster
diagram += client_cluster
diagram += infrastructure_cluster
diagram += hardware_cluster
diagram += backend_cluster

diagram += robot_core
diagram += kinematics
diagram += icp_module
diagram += sensor_abstraction
diagram += odometry_fusion
diagram += web_socket
diagram += tcp_server
diagram += web_worker
diagram += linux_os
diagram += fleet_management
diagram += deployment_service
diagram += cesium_engine
diagram += potree_viewer
diagram += lab_notebook
diagram += Sharp_IR
diagram += Hokuyo
diagram += Kinect
diagram += L3G4200D
diagram += hardware_unit

diagram += Sharp_IR
diagram += Hokuyo
diagram += Kinect
diagram += L3G4200D
diagram += robot_core

diagram += robot_core
diagram += fleet_management
diagram += linux_os
diagram += deployment_service

diagram += web_socket
diagram += cesium_engine
diagram += tcp_server
diagram += IotTopic

diagram += kinematics
diagram += web_worker
diagram += potree_viewer

diagram += robot_core
diagram += lab_notebook

diagram.render("arch_view.svg")