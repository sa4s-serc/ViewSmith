from diagrams import Block, Group, Cluster, Relationship
from diagrams.onprem.client import Client
from diagrams.onprem.monitoring import Monitoring
from diagrams.onprem.database import Database, Postgresql
from diagrams.onprem.security import Firewall, Idp
from diagrams.programming.framework import Flask
from diagrams.programming.language import Cpp
from diagrams.onprem.queue import Kafka
from diagrams.onprem.network import LoadBalancer
from diagrams.generic.virtualization import VirtualMachine
from diagrams.k8s.controlplane import Kubelet

# Define Styles for components
style_robot = "fill:#E6F7FF;stroke:#0066CC;stroke-width:2px"
style_controller = "fill:#FFF3E0;stroke:#FF9800;stroke-width:2px"
style_solver = "fill:#E8F5E9;stroke:#4CAF50;stroke-width:2px"
style_estimation = "fill:#F3E5F5;stroke:#9C27B0;stroke-width:2px"
style_safety = "fill:#FFEBEE;stroke:#F44336;stroke-width:2px"
style_config = "fill:#FBE9E7;stroke:#FF5722;stroke-width:1px;stroke-dasharray: 5 5"

# Create Blocks for Logical Layers
safety_layer = Group("Safety Layers", style_safety)
estimation_layer = Group("State Estimation", style_estimation)
controller_layer = Group("WBC Control Core", style_controller)
solver_layer = Group("HQP Solver", style_solver)
planning_layer = Group("DCM Planner", style_robot)
config_layer = Group("Configuration & Plugins", style_config)

# Define Components (Nodes)
# 1. External Environment
talos_robot = Client("TALOS Robot", "Physical System", style=style_robot)
gazebo_sim = VirtualMachine("Gazebo Simulation", style=style_robot)
pal_physics = VirtualMachine("pal_physics_simulator", style=style_robot)
user = Client("Operator/Developer", style=style_robot)

# 2. Safety Layers
dcm_monitor = Monitoring("DCM Monitor", "Global Safety", style=style_safety)
foot_monitor = Monitoring("Foot Monitor", "Contact Safety", style=style_safety)
joint_limits = Monitoring("Joint Limits", "Local Safety", style=style_safety)

# 3. State Estimation
kinematic_estimator = Database("KinematicStateEstimator", "IMU/Joints Only", style=style_estimation)
legged_estimator = Database("LeggedStateEstimator", "IMU+Force Sensors", style=style_estimation)
sensor_data = Kafka("Sensors (/floating_base_pose, F/T)", "Input Source", style=style_estimation)

# 4. WBC Control Core
wbc_base = Flask("WalkingWBCTalosBase", "Abstract Base Class", style=style_controller)
task_stack = Flask("Task Stack", "Hierarchical Tasks", style=style_controller)
controller_manager = Flask("controller_manager", "ROS Manager", style=style_controller)
initializer = Flask("locomotion_controller_initializer", "Lifecycle Manager", style=style_controller)

# 5. HQP Solver
ariles_solver = Database("ariles", "HQP Solver Library", style=style_solver)
task_constraints = Database("Constraints", "Friction/Torque/Joint Limits", style=style_solver)
task_objectives = Database("Objectives", "COM/POSE/PLACEMENT", style=style_solver)

# 6. DCM Planner
dcm_planner = Flask("DCM Controller", "High-Level Planning", style=style_robot)
dynamic_formulations = Flask("Dynamics Formulations", "Full/Reduced Models", style=style_robot)

# 7. Configuration & Plugins
config_yaml = Postgresql("biped_parameters.yaml", "Robot Config", style=style_config)
wbc_plugin = Flask("WBC Plugin", "Pluginlib Loader", style=style_config)
models = Block("Robot Models", style=style_config)
full_body = Block("full_v2", "Full Body Dynamics", style=style_config)
lower_body = Block("lower_body_torso_head", "Lower Body Only", style=style_config)
fixed_upper = Block("fixed_upper_body", "Fixed Kinematics", style=style_config)

# Relationships
# User/Environment to System
user >> talos_robot
user >> gazebo_sim
user >> pal_physics
gazebo_sim >> talos_robot
pal_physics >> talos_robot

# Safety Layer Interactions
talos_robot >> dcm_monitor
talos_robot >> foot_monitor
talos_robot >> joint_limits
dcm_monitor >> talos_robot  # Recovery
foot_monitor >> talos_robot  # Recovery

# State Estimation Flow
sensor_data >> kinematic_estimator
sensor_data >> legged_estimator
kinematic_estimator >> controller_layer
legged_estimator >> controller_layer

# WBC Core Architecture
controller_manager >> initializer
initializer >> wbc_base
wbc_base >> task_stack
task_stack >> task_constraints
task_stack >> task_objectives

# Solver Integration
task_constraints >> ariles_solver
task_objectives >> ariles_solver
ariles_solver >> task_stack  # Feed solution back
task_stack >> talos_robot

# DCM Planning Flow
dcm_planner >> task_stack  # Provide references
task_stack >> dcm_planner  # Feedback
dynamic_formulations >> dcm_planner
dcm_planner >> pal_physics  # Simulation target

# Configuration & Plugin System
config_yaml >> wbc_plugin
wbc_plugin >> wbc_base
wbc_plugin >> models
full_body >> models
lower_body >> models
fixed_upper >> models

# Control Flow Annotations
Relationship(user, "Command Input", talos_robot)
Relationship(sensor_data, "Sensor Fusion", controller_layer)
Relationship(ariles_solver, "Optimization Execution", task_stack)
Relationship(dcm_planner, "Trajectory Generation", talos_robot)