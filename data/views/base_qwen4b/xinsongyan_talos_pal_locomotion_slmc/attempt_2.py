from diagrams import Cloud
from diagrams.onprem.robotics import RobomakerDevelopmentEnvironment
from diagrams.onprem.robotics import RobomakerSimulator
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import Consul
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import Python
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision

# Define the main system architecture
main_system = Cloud("xinsongyan_talos_pal_locomotion_slmc")

# 1. High-Level Behavior Layer (High-Level Planning)
main_system.add(StartEnd("Behavior Layer (High-Level)"), "Behavior Layer", style="fill=lightblue", label="Behavior Policies\n(Step, Balance, Debris)")

# 2. Task Generation Layer (Task Stack)
main_system.add(Process("Task Generation Layer"), "Task Generation", style="fill=lightgreen", label="GO_TO_COM\nMAINTAIN_ORIENT\nCONTACT_FORCES")

# 3. Core Control Logic (WBC Solver)
main_system.add(Process("wbc_weighted_dynamics_talos.cpp/h"), "WBC Solver (HQPSolver)", style="fill=lightyellow", label="Optimization Engine\nFriction Cones\nJoint Limits")

# 4. Execution Layer (Local Controllers)
main_system.add(Process("biped_controller.cpp"), "Execution Layer", style="fill=lightred", label="Local Joint Controllers\nInverse Dynamics/Impedance")

# 5. Safety & Monitoring Layers
main_system.add(Process("dcm_monitor.cpp"), "DCM Monitor", style="fill=lightpink", label="Center of Mass\nDivergence Check")
main_system.add(Process("foot_contact_monitor.cpp"), "Foot Contact Monitor", style="fill=lightpink", label="Single/Dual Support\nValidation")
main_system.add(Process("joint_constraints.cpp"), "Local Joint Constraints", style="fill=lightpink", label="Pos/Vel/Torque Limits")

# 6. State Estimation
main_system.add(Redis("estimator/*.yaml"), "State Estimation", style="fill=lightcyan", label="IMU/F/T Sensors\nBias Estimation")

# 7. Plugin Architecture (ROS Pluginlib)
main_system.add(RabbitMQ("pluginlib"), "Pluginlib System", style="fill=lightgray", label="Dynamic Loading\nVariant Selection")

# 8. Configuration Management
main_system.add(Process("biped_parameters_full_v2.yaml"), "Configuration (YAML)", style="fill=lightorange", label="Geometry, Bounds,\nWeights, Gains")

# 9. Simulation Interfaces
main_system.add(Python("Gazebo"), "Gazebo (Abstract)", style="fill=lightgray", label="General Physics")
main_system.add(Python("PalPhysics"), "PalPhysics (High-Fidelity)", style="fill=lightbrown", label="Actuator Dynamics\nTest Rig")

# Connectors and Relationships

# 1. Behavior -> Task Generation
main_system.add_edge(StartEnd("Behavior Layer (High-Level)"), Process("Task Generation Layer"), style="dynamic", label="Task References\n(COM, Trajectories)")

# 2. Task Generation -> WBC Solver
main_system.add_edge(Process("Task Generation Layer"), Process("WBC Solver (HQPSolver)"), style="dynamic", label="Optimization Tasks\nQP Formulation")

# 3. WBC Solver -> Execution Layer
main_system.add_edge(Process("WBC Solver (HQPSolver)"), Process("Execution Layer"), style="dynamic", label="Computed Torques\n(Tau)")

# 4. Solver -> Safety/Monitoring Checks (Embedded in Optimization)
main_system.add_edge(Process("WBC Solver (HQPSolver)"), Process("DCM Monitor"), style="unidirectional", label="COM State Check")
main_system.add_edge(Process("WBC Solver (HQPSolver)"), Process("Foot Contact Monitor"), style="unidirectional", label="Support Polygon Check")
main_system.add_edge(Process("WBC Solver (HQPSolver)"), Process("Local Joint Constraints"), style="unidirectional", label="Constraint Enforcement")

# 5. Safety/Monitoring -> Execution (Feedback/Shutdown)
main_system.add_edge(Process("DCM Monitor"), Process("Execution Layer"), style="unidirectional", label="Shut Down Signal")
main_system.add_edge(Process("Foot Contact Monitor"), Process("Execution Layer"), style="unidirectional", label="Load Distribution")
main_system.add_edge(Process("Local Joint Constraints"), Process("Execution Layer"), style="unidirectional", label="Constraint Violation")

# 6. Execution -> State Estimation (Data Flow)
main_system.add_edge(Process("Execution Layer"), Redis("State Estimation"), style="unidirectional", label="Joint Data\nKinematics")

# 7. State Estimation -> WBC Solver (Feedback Loop)
main_system.add_edge(Redis("State Estimation"), Process("WBC Solver (HQPSolver)"), style="unidirectional", label="Floating Base State\n(x, v, omega)")

# 8. Pluginlib -> Solver
main_system.add_edge(RabbitMQ("Pluginlib System"), Process("WBC Solver (HQPSolver)"), style="unidirectional", label="Dynamic Spawning\nClass Selection")

# 9. Configuration -> Components (Parameter Injection)
main_system.add_edge(Process("Configuration (YAML)"), Process("Task Generation Layer"), style="unidirectional", label="Task Weights, Bounds")
main_system.add_edge(Process("Configuration (YAML)"), Redis("State Estimation"), style="unidirectional", label="Sensor Noise, Bias")
main_system.add_edge(Process("Configuration (YAML)"), Process("Execution Layer"), style="unidirectional", label="Controller Gains, Limits")
main_system.add_edge(Process("Configuration (YAML)"), Process("WBC Solver (HQPSolver)"), style="unidirectional", label="Physics Params, Friction")

# 10. Simulation Interfaces
main_system.add_edge(Process("WBC Solver (HQPSolver)"), Python("Gazebo"), style="dynamic", label="Control Commands")
main_system.add_edge(Process("WBC Solver (HQPSolver)"), Python("PalPhysics"), style="dynamic", label="Real-Time Control")

# 11. Simulation Environment Connection
main_system.add_edge(RobomakerDevelopmentEnvironment("Simulation Environment"), Python("Gazebo"), style="unidirectional", label="Physics Engine")
main_system.add_edge(RobomakerDevelopmentEnvironment("Simulation Environment"), Python("PalPhysics"), style="unidirectional", label="Physics Engine")

# Finalize cluster with context
main_system.add_edge(Process("WBC Solver (HQPSolver)"), RobomakerDevelopmentEnvironment("Simulation Environment"), style="dynamic", label="Real-Time Control Loop")