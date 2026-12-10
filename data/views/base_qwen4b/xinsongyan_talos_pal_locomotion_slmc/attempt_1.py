from diagrams import Clus
from diagrams.aws.robotics import RobomakerDevelopmentEnvironment
from diagrams.gcp.ml import AutoML
from diagrams.programming.language import Python
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Process
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import Consul

# Define the main system components
main_system = Clus("xinsongyan_talos_pal_locomotion_slmc")

# Layer 1: High-Level Behavior Layer
main_system.add(StartEnd("Behavior Layer (High-Level)"), "Behavior Layer", style="fill=lightblue", fontsize=14)

# Layer 2: Task Generation Layer
main_system.add(Process("Task Generation Layer"), "Task Generation Layer", style="fill=lightgreen", fontsize=14)

# Layer 3: Core Control Logic (WBC Solver)
main_system.add(Process("wbc_weighted_dynamics_talos.cpp/h"), "Solver Layer (HQPSolver)", style="fill=lightyellow", fontsize=14)

# Layer 4: Execution Layer
main_system.add(Process("biped_controller.cpp"), "Execution Layer (Local Controllers)", style="fill=lightred", fontsize=14)

# Layer 5: Safety and Monitoring
main_system.add(Process("dcm_monitor.cpp"), "DCM Monitor", style="fill=lightpink", fontsize=12)
main_system.add(Process("foot_contact_monitor.cpp"), "Foot Contact Monitor", style="fill=lightpink", fontsize=12)
main_system.add(Process("joint_constraints.cpp"), "Local Joint Constraints", style="fill=lightpink", fontsize=12)

# Layer 6: State Estimation
main_system.add(Redis("estimator/*.yaml"), "State Estimation (IMU/F/T)", style="fill=lightcyan", fontsize=12)

# Layer 7: Plugin Architecture
main_system.add(RabbitMQ("pluginlib"), "Pluginlib (Dynamic Loading)", style="fill=lightgray", label="ROS Pluginlib")

# Layer 8: Configuration
main_system.add(Process("biped_parameters_full_v2.yaml"), "YAML Configuration Management", style="fill=lightorange", fontsize=12)

# Connectors and Relationships

# Behavior -> Task Generation
main_system.add_edge(StartEnd("Behavior Layer (High-Level)"), Process("Task Generation Layer"), style="dynamic", label="Desired References (COM, Trajectories)")

# Task Generation -> Solver
main_system.add_edge(Process("Task Generation Layer"), Process("Solver Layer (HQPSolver)"), style="dynamic", label="Optimization Tasks")

# Solver -> Execution
main_system.add_edge(Process("Solver Layer (HQPSolver)"), Process("Execution Layer (Local Controllers)"), style="dynamic", label="Computed Torques (τ)")

# Solver -> Safety (Monitoring)
main_system.add_edge(Process("Solver Layer (HQPSolver)"), Process("DCM Monitor"), style="unidirectional", label="COM State")
main_system.add_edge(Process("Solver Layer (HQPSolver)"), Process("Foot Contact Monitor"), style="unidirectional", label="Weight Distribution")
main_system.add_edge(Process("Solver Layer (HQPSolver)"), Process("Local Joint Constraints"), style="unidirectional", label="Torque Commands")

# Safety -> Execution (Feedback Loop for safety checks)
main_system.add_edge(Process("DCM Monitor"), Process("Execution Layer (Local Controllers)"), style="unidirectional", label="Shut Down Signal")
main_system.add_edge(Process("Foot Contact Monitor"), Process("Execution Layer (Local Controllers)"), style="unidirectional", label="Support Requirements")
main_system.add_edge(Process("Local Joint Constraints"), Process("Execution Layer (Local Controllers)"), style="unidirectional", label="Limits Enforcement")

# Execution -> State Estimation (Feedback)
main_system.add_edge(Process("Execution Layer (Local Controllers)"), Redis("State Estimation (IMU/F/T)"), style="unidirectional", label="Joint Data")

# State Estimation -> Solver (Feedback)
main_system.add_edge(Redis("State Estimation (IMU/F/T)"), Process("Solver Layer (HQPSolver)"), style="unidirectional", label="Base State (x, v)")

# Plugins -> Core Logic
main_system.add_edge(RabbitMQ("ROS Pluginlib"), Process("Solver Layer (HQPSolver)"), style="unidirectional", label="Dynamic Spawning/Loading")

# Configuration -> All Components
main_system.add_edge(Process("YAML Configuration Management"), Process("Task Generation Layer"), style="unidirectional", label="Weights, Bounds")
main_system.add_edge(Process("YAML Configuration Management"), Process("State Estimation (IMU/F/T)"), style="unidirectional", label="Noise Covariance, Bias")
main_system.add_edge(Process("YAML Configuration Management"), Process("Execution Layer (Local Controllers)"), style="unidirectional", label="Gains, Limits")

# External Simulation Interface
main_system.add_edge(Process("Solver Layer (HQPSolver)"), Python("pal_physics_simulator"), label="Control Commands", style="dynamic")

# Connect to external simulation environment
from diagrams.aws.general import Generic
main_system.add_edge(RobomakerDevelopmentEnvironment("Simulation Environment"), RobomakerDevelopmentEnvironment("Gazebo / PalPhysics"), style="unidirectional")
main_system.add_edge(RobomakerDevelopmentEnvironment("Gazebo / PalPhysics"), Python("pal_physics_simulator"), style="unidirectional")

# Finalize cluster with context
main_system.add_edge(Process("Solver Layer (HQPSolver)"), RobomakerDevelopmentEnvironment("Simulation Environment"), style="dynamic", label="Real-time Control Loop")