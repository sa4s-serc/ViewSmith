from diagrams import Diagram, Cluster
from diagrams.programming.language import Python, Cpp
from diagrams.programming.web import Html, Javascript
from diagrams.onprem.webserver import Nginx
from diagrams.onprem.database import CouchDb
from diagrams.onprem.storage import S3
from diagrams.onprem.cloud import Linux
from diagrams.onprem.iac import Docker
from diagrams.onprem.queue import Kafka
from diagrams.onprem.security import Firewall
from diagrams.onprem.monitoring import Grafana
from diagrams.programming.framework import Flask
from diagrams.onprem.vcs import Git
from diagrams.onprem.iac import Ansible

with Diagram("Mobile Robotics Framework: Hybrid Backend-Frontend Architecture", show_keys=False, direction="TB", ratio="compress"):

    # Top Layer: Frontend Visualization
    frontend_cluster = Cluster("Frontend: WebGL Visualization Engine", backcolor="#e6f3ff", fillcolor="#e6f3ff")
    with frontend_cluster:
        web_viewer = Html("Web Viewer (viewer.html)")
        viz_engine = Javascript("Visualization Engine")
        viz_engine.part("Three.js", "Rendering Core")
        viz_engine.part("CesiumJS", "Geospatial Engine")
        viz_engine.part("Potree", "Point Cloud Engine")
        viz_engine.part("Web Workers", "Offload Geometry/Compute")
        web_viewer ~>> viz_engine
        web_viewer ~>> Javascript("User Interface (dat.gui, jQuery)")

    # Middle Layer: WebAssembly Compute Bridge
    wasm_cluster = Cluster("Middle: High-Performance Compute (WASM)", backcolor="#fff4e6", fillcolor="#fff4e6")
    with wasm_cluster:
        wasm_runtime = Javascript("Emscripten Runtime")
        wasm_runtime.part("HEAP32/HEAPU8", "Memory Management")
        wasm_runtime.part("Python Bridge", "JS <-> WASM Glue")
        wasm_runtime.part("Virtual File System (VFS)", "Client-side Storage")
        
        compute_kernel = Cpp("Compute Kernel (C++)")
        compute_kernel.part("ICP Algorithm", "Iterative Closest Point")
        compute_kernel.part("Matrix Algebra", "High-Precision Math")
        compute_kernel.part("Precision Arithmetic", "BigInteger/Long Logic")
        
        wasm_runtime <<-> compute_kernel

    # Bottom Layer: Backend Robotics Logic
    backend_cluster = Cluster("Backend: Robotics Core (ROS/Python)", backcolor="#f0f0f0", fillcolor="#f0f0f0")
    with backend_cluster:
        robot_controller = Python("Robot Controller")
        robot_controller.part("Robot Class", "Kinematics & Lifecycle")
        robot_controller.part("Odometry Handler", "Encoder Processing")
        
        sensor_suite = Python("Sensor Suite")
        sensor_suite.part("Sharp IR Driver", "Obstacle Detection")
        sensor_suite.part("Hokuyo LiDAR", "2D Scanning")
        sensor_suite.part("Kinect RGB-D", "3D Depth & Color")
        sensor_suite.part("IMU/Gyro", "Heading Estimation")
        
        mapping_algo = Python("Mapping & Localization")
        mapping_algo.part("ICP (Python)", "Algorithm Logic")
        mapping_algo.part("State Estimation", "EKF/RANSAC")
        
        robot_controller <<-> sensor_suite
        robot_controller <<-> mapping_algo
        mapping_algo <<-> Python("Data Publisher (ROS)")
        robot_controller <<-> Python("Data Publisher (ROS)")

    # Infrastructure & Deployment
    infra_cluster = Cluster("Infrastructure & Deployment", backcolor="#e6ffe6", fillcolor="#e6ffe6")
    with infra_cluster:
        os_layer = Linux("Ubuntu Embedded OS")
        os_layer.part("Upstart Services", "System Init")
        os_layer.part("Fleet Orchestration", "Master-Worker Scripts")
        
        web_server = Nginx("Nginx Web Server")
        web_server <<-> web_viewer
        
        storage = S3("Data Storage (S3/Binary Logs)")
        storage <<-> Python("Data Logger")
        
        firewall = Firewall("Network Security")
        firewall >> web_server

    # External Systems
    external_cluster = Cluster("External Systems & Curriculum", backcolor="#ffe6e6", fillcolor="#ffe6e6")
    with external_cluster:
        ros_network = HTML("ROS Network (Localhost/Gateway)")
        ros_network <<-> backend_cluster
        ros_network <<-> web_server
        
        education = Python("Educational Curricula (Jupyter Notebooks)")
        education.part("Lab 0-7", "Calibration to SLAM")
        education.part("Controller", "Teleoperation")
        education ..> Python("Algorithm Prototyping")

    # Connectivity & Data Flow
    web_viewer ..> wasm_runtime
    wasm_runtime ..> mapping_algo
    mapping_algo ..> storage
    backend_cluster ..> ros_network
    education ..> backend_cluster

    # Styling for clarity
    web_viewer.fillcolor = "#e6f3ff"
    wasm_runtime.fillcolor = "#fff4e6"
    backend_cluster.fillcolor = "#f0f0f0"