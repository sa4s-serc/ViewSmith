from graphviz import Digraph

graph = Digraph(
    comment="TALOS PAL Locomotion — Consolidated Architecture",
    format="png",
    graph_attr={"label": "TALOS PAL Locomotion — WBC Layered Control Architecture", "labelloc": "t", "fontsize": "20"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
    edge_attr={"fontname": "Helvetica"},
)

# Style presets
base_style = "rounded,filled"
base_fill = "#dbeafe"
variant_fill = "#dbeafe"
wbc_fill = "#dcfce7"
solver_fill = "#fef9c3"
monitor_fill = "#fee2e2"
test_fill = "#ecfeff"
config_fill = "#f3e8ff"
launch_fill = "#ffedd5"

# ---- Configuration & Strategy Layer ----
config = Digraph("config", comment="Configuration Layer", graph_attr={"style": "dashed", "label": "Configuration & Strategy Pattern"})
config.node("robot_variant", "robot launch arg", fill="white", style=base_style, color="#64748b", fontcolor="#334155")
config.node("yaml_params", "YAML parameter files\n(controller / biped / wbc / estimator /\nsensors)", fill=config_fill, style=base_style, color="#6d28d9", fontcolor="#4c1d95")
config.node("ros_params", "ROS parameter entries via\nariles framework", fill=config_fill, style=base_style, color="#6d28d9", fontcolor="#4c1d95")
config.node("strategy", "Strategy selection:\nfull_v2 / lower_body_torso_head /\nfull_v2_fixed_upper_body", fill="white", style=base_style, color="#64748b", fontcolor="#334155")
config.node("safe_init", "safe_controller_initialization\n(executable)", fill=launch_fill, style=base_style, color="#c2410c", fontcolor="#450a0a")
config.node("legacy_controller", "Legacy walking_controller\n(position control)", fill="#e5e7eb", style=base_style, color="#94a3b8", fontcolor="#1f2937")
config.node("spawner", "controller_manager spawner\n(rosrun controller_manager spawner)", fill="#e5e7eb", style=base_style, color="#64748b", fontcolor="#1f2937")
config.edge("robot_variant", "yaml_params", label="selects")
config.edge("robot_variant", "strategy", label="maps to", style="dashed")
config.edge("yaml_params", "ros_params", label="loaded into", style="dashed")
config.edge("ros_params", "strategy", label="drives", style="dashed")
config.edge("safe_init", "legacy_controller", label="waits for\ncontroller_manager", style="dashed")
config.edge("legacy_controller", "wbc_controller", label="migrates to", style="dashed", color="#c2410c")
config.edge("spawner", "wbc_controller", label="spawns", style="dashed")
config.edge("strategy", "wbc_controller", label="pluginlib\nClassLoader", style="dashed", color="#c2410c")

# ---- Core WBC Layered Architecture ----
core = Digraph("core", comment="Core WBC Architecture", graph_attr={"style": "solid", "label": "Core WBC Layered Architecture"})
core.node("walking_wbc_base", "WalkingWBCTalosBase\n(walking_wbc_base.h)\nshared WBC task setup +\ninherited update() driver", fill=base_fill, style=base_style, color="#1d4ed8", fontcolor="#0f172a")
core.node("wbc_weighted", "WbcWeightedDynamicCopTALOS\n(default full_v2)\nEE/gripper tracking", fill=variant_fill, style=base_style, color="#1e40af", fontcolor="#0f172a")
core.node("fixed_upper", "WalkingWBCTalosFixedUpperBody\n(upper body joints no-control)", fill=variant_fill, style=base_style, color="#1e40af", fontcolor="#0f172a")
core.node("lower_body_torso_head", "WalkingWBCTalosLowerBodyTorsoHead\n(torso/head uncontrolled)", fill=variant_fill, style=base_style, color="#1e40af", fontcolor="#0f172a")
core.node("generic_meta_task", "GenericMetaTask\n(meta-task / two-level QP)\nreconfigures constraints &\nobjectives on leg switching", fill=wbc_fill, style=base_style, color="#15803d", fontcolor="#064e3b")
core.node("task_stack", "Task stack (std::vector<TaskAbstractPtr>)\nCOM / base / swing-leg /\nfoot-relative / angular momentum\n+ torque & friction constraints", fill=wbc_fill, style=base_style, color="#15803d", fontcolor="#064e3b")
core.node("biped_wbc_base", "pal_locomotion::BipedWbcBase\n(PLUGINLIB_EXPORT_CLASS)", fill="#e0f2fe", style=base_style, color="#0369a1", fontcolor="#0c4a6e")
core.edge("walking_wbc_base", "biped_wbc_base", label="extends", style="dashed", color="#1d4ed8")
core.edge("wbc_weighted", "biped_wbc_base", label="extends", style="dashed", color="#1e40af")
core.edge("fixed_upper", "biped_wbc_base", label="extends", style="dashed", color="#1e40af")
core.edge("lower_body_torso_head", "biped_wbc_base", label="extends", style="dashed", color="#1e40af")
core.edge("biped_wbc_base", "walking_wbc_base", label="uses", style="dashed", color="#1d4ed8")
core.edge("generic_meta_task", "task_stack", label="configures", style="dashed", color="#15803d")
core.edge("task_stack", "wbc_weighted", label="drives", style="dashed", color="#15803d")
core.edge("task_stack", "fixed_upper", label="drives", style="dashed", color="#15803d")
core.edge("task_stack", "lower_body_torso_head", label="drives", style="dashed", color="#15803d")

# ---- Solver & Estimator Layer ----
solver = Digraph("solver", comment="Solver & Estimator", graph_attr={"style": "solid", "label": "Solver & Estimator Layer"})
solver.node("qp_solver", "QpSimpleQPMAD\n(solver plugin)\nHQP two-level QP solver", fill=solver_fill, style=base_style, color="#b45309", fontcolor="#451a03")
solver.node("controller", "BipedDCMController\n(config/controller_parameters_common.yaml)\ndt: 0.002 | estimator_dt: 0.001", fill=solver_fill, style=base_style, color="#b45309", fontcolor="#451a03")
solver.node("dynamics_reduced", "dynamics_reduced_friction_cone\n4-DOF friction cone basis per foot\nfoot orientation objective ×100", fill=solver_fill, style=base_style, color="#b45309", fontcolor="#451a03")
solver.node("estimator", "kinematic_state_estimator\n(default) / legged_state_estimator\n(foot-only, switching, simulator\nground-truth variants)", fill="#e0f2fe", style=base_style, color="#0284c7", fontcolor="#062a48")
solver.node("odom", "odometry / TF\n100 Hz cutoff filters\nbias estimation | fix_yaw: true", fill="#e0f2fe", style=base_style, color="#0284c7", fontcolor="#062a48")
solver.edge("controller", "qp_solver", label="solves", style="bold", color="#b45309")
solver.edge("controller", "dynamics_reduced", label="formulation", style="dashed")
solver.edge("controller", "task_stack", label="consumes", style="dashed")
solver.edge("controller", "estimator", label="state feedback", style="dashed", color="#0284c7")
solver.edge("estimator", "odom", label="uses", style="dashed", color="#0284c7")

# ---- State Machine & Safety Layer ----
state = Digraph("state", comment="State Machine & Safety", graph_attr={"style": "solid", "label": "State Machine & Safety Layer"})
state.node("state_machine", "State Machine (biped_parameters.yaml)\nDS (default 2.0s) → SS (2.0s) →\nquasi-static walk → dynamic walk →\nmanipulation", fill="#fef9c3", style=base_style, color="#a16207", fontcolor="#451a03")
state.node("dcm_monitor", "DCM Monitor\nCOM within support polygon\n(disabled during dynamic walk)", fill=monitor_fill, style=base_style, color="#b91c1c", fontcolor="#7f1d1d")
state.node("foot_monitor", "Foot Contact Monitor\n(FT weight distribution)\nthresh: 180 N | min contact: 50 N", fill=monitor_fill, style=base_style, color="#b91c1c", fontcolor="#7f1d1d")
state.node("inv_dyn_monitor", "BipedInverseDynamicsMonitorController\n(joint torque monitoring)", fill=monitor_fill, style=base_style, color="#b91c1c", fontcolor="#7f1d1d")
state.node("local_safety", "Local Joint Control Safety\n(talos_controller_configuration /\ndisable_safety_for_joints)", fill=monitor_fill, style=base_style, color="#b91c1c", fontcolor="#7f1d1d")
state.node("icp", "ICP gain: 1.2\nCOM reference errors:\nDS 0.03 | SS 0.015", fill="#fef9c3", style=base_style, color="#a16207", fontcolor="#451a03")
state.edge("state_machine", "wbc_weighted", label="selects WBC\nvariant", style="dashed")
state.edge("state_machine", "task_stack", label="reconfigures", style="dashed")
state.edge("wbc_weighted", "dcm_monitor", label="monitors", style="dashed", color="#b91c1c")
state.edge("wbc_weighted", "foot_monitor", label="monitors", style="dashed", color="#b91c1c")
state.edge("wbc_weighted", "inv_dyn_monitor", label="monitors", style="dashed", color="#b91c1c")
state.edge("local_safety", "fixed_upper", label="bounds joints", style="dashed", color="#b91c1c")
state.edge("local_safety", "lower_body_torso_head", label="bounds joints", style="dashed", color="#b91c1c")
state.edge("icp", "task_stack", label="feeds", style="dashed")

# ---- Testing Layer ----
test = Digraph("test", comment="Testing Layer", graph_attr={"style": "solid", "label": "Testing Layer"})
test.node("gtest_suite", "12 gtest-based tests\n(launch-file wrappers)", fill=test_fill, style=base_style, color="#1d4ed8", fontcolor="#0f172a")
test.node("test_utils", "test_utils.h\nreusable spawn-wait helper", fill=test_fill, style=base_style, color="#1d4ed8", fontcolor="#0f172a")
test.node("test_config", "test/config/*.yaml\ntest/data/ YAMLs", fill=test_fill, style=base_style, color="#1d4ed8", fontcolor="#0f172a")
test.node("ground_truth", "Model-based ground truth\npal::rbcomposite::URDFModel\n(from parameter server)\nexact foot poses (no TF)", fill=test_fill, style=base_style, color="#1d4ed8", fontcolor="#0f172a")
test.node("spawner_wait", "rosrun controller_manager\nspawner | 20 s waits", fill="#e5e7eb", style=base_style, color="#64748b", fontcolor="#1f2937")
test.node("time_profiler", "rosbag introspection\n/ introspect_data\nTimeProfiler", fill=test_fill, style=base_style, color="#1d4ed8", fontcolor="#0f172a")
test.edge("gtest_suite", "test_utils", label="uses", style="dashed")
test.edge("gtest_suite", "test_config", label="loads", style="dashed")
test.edge("gtest_suite", "spawner_wait", label="spawns via", style="dashed")
test.edge("gtest_suite", "ground_truth", label="uses", style="dashed")
test.edge("test_config", "ground_truth", label="reads URDF", style="dashed")
test.edge("gtest_suite", "time_profiler", label="introspects", style="dashed")

# ---- Assemble main graph ----
# Fix: node() expects an HTML label string, not a Dot node object.
# Create a small wrapper node with an HTML label referencing the cluster.
def cluster_node(name, dot, xlabel):
    return dot.name, xlabel

graph.node("config", "Configuration & Strategy\n(launch argument → ROS params)", xlabel="Configuration & Strategy\n(launch argument → ROS params)")
graph.node("core", "Core WBC Architecture", xlabel="Core WBC Architecture")
graph.node("solver", "Solver & Estimator", xlabel="Solver & Estimator")
graph.node("state", "State Machine & Safety", xlabel="State Machine & Safety")
graph.node("test", "Testing", xlabel="Testing")

graph.edge("config", "core", label="selects WBC class", style="dashed", color="#c2410c")
graph.edge("core", "solver", label="solves & consumes state", style="dashed", color="#b45309")
graph.edge("state", "core", label="drives task reconfiguration", style="dashed", color="#a16207")
graph.edge("test", "core", label="exercises", style="dashed", color="#1d4ed8")
graph.edge("test", "solver", label="validates", style="dashed", color="#1d4ed8")

graph.render("talos_pal_locomotion_architecture", cleanup=True)