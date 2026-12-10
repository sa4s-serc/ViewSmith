from diagrams import Cloud, Database, Shape, Message, Graphviz
from diagrams.gcp.cloudfunctions import CloudFunction
from diagrams.firebase import RealtimeDatabase
from diagrams.onprem.container import KubernetesPod
from diagrams.onprem.vcs import Git
from diagrams.programming.language import Python, JavaScript, Csharp
from diagrams.programming.flowchart import StartEnd, Decision, Process

# Define clusters for different architectural domains
simulation_brain = Cluster("Simulation Core (CoppeliaSim)", "dashed")
unity_layer = Cluster("Visualization & UI (Unity)", "dashed")
cloud_infra = Cluster("Cloud Infrastructure (GCP/Firebase)", "dashed")
hardware = Cluster("Hardware & 3D Components", "dashed")

# Define nodes
robot_core = Python("main.py", fillcolor="#FFE0BD")
sim_engine = Python("sim.py", fillcolor="#FFE0BD")
robot_class = Python("robot.py", fillcolor="#FFE0BD")
ik_solver = Python("cinematica_inversa.ipynb", fillcolor="#FFE0BD")
ocr_pipeline = Python("OCR_Lite.py", fillcolor="#FFE0BD")
classification = Python("LettersNumbersClassification.py", fillcolor="#FFE0BD")
unity_assets = Shape("warehouse_simulation_export.unitypackage", shape="cylinder", fillcolor="#E0F7FA")
web_dashboard = Shape("index.html", shape="cylinder", fillcolor="#E0F7FA")
cloud_stt = Cloud("Google Cloud Functions", fillcolor="#E3F2FD")
firebase_db = Database("Firebase Realtime Database", fillcolor="#E0F2F1")
git_repo = Git("abel-gr_warehouse-robot", fillcolor="#FFF9C4")
web_backend = JavaScript("js", fillcolor="#E0F7FA")
robot_terminal = Shape("Robot Arm", shape="box", fillcolor="white")

# Define relations
# Simulation Core
robot_core >> sim_engine >> robot_class
sim_engine >> ik_solver
robot_class >> ocr_pipeline
ocr_pipeline >> classification
classification >> robot_class

# Unity Layer
unity_assets >> web_dashboard

# Cloud Infrastructure
cloud_stt >> firebase_db
firebase_db >> web_dashboard

# Hardware
robot_class >> robot_terminal
sim_engine >> robot_terminal

# Integration
robot_core >> cloud_stt
robot_class >> firebase_db
web_dashboard >> cloud_stt
web_dashboard >> firebase_db

# Create graph
G = Graphviz(digraph="TD")

# Add clusters
G.add(simulation_brain, cls=Cluster)
G.add(unity_layer, cls=Cluster)
G.add(cloud_infra, cls=Cluster)
G.add(hardware, cls=Cluster)

# Add nodes
G.add(robot_core, cls=Shape, shape="box")
G.add(sim_engine, cls=Shape, shape="box")
G.add(robot_class, cls=Shape, shape="box")
G.add(ik_solver, cls=Shape, shape="box")
G.add(ocr_pipeline, cls=Shape, shape="box")
G.add(classification, cls=Shape, shape="box")
G.add(unity_assets, cls=Shape, shape="cylinder")
G.add(web_dashboard, cls=Shape, shape="cylinder")
G.add(cloud_stt, cls=Cloud, shape="cloud")
G.add(firebase_db, cls=Database, shape="database")
G.add(git_repo, cls=Git, shape="git")
G.add(web_backend, cls=JavaScript, shape="box")
G.add(robot_terminal, cls=Shape, shape="box")

# Add relationships
G.add((robot_core, sim_engine), cls=Message, label="Init & Loop")
G.add((sim_engine, robot_class), cls=Message, label="Control")
G.add((robot_class, ocr_pipeline), cls=Message, label="Vision Input")
G.add((ocr_pipeline, classification), cls=Message, label="Parse Data")
G.add((classification, robot_class), cls=Message, label="Decision")
G.add((robot_class, robot_terminal), cls=Message, label="Actuation")
G.add((robot_core, cloud_stt), cls=Message, label="Voice Cmd")
G.add((robot_class, firebase_db), cls=Message, label="Sync State")
G.add((web_dashboard, cloud_stt), cls=Message, label="Voice Cmd")
G.add((cloud_stt, firebase_db), cls=Message, label="Speech Processing")
G.add((firebase_db, web_dashboard), cls=Message, label="Real-time Update")
G.add((unity_assets, web_dashboard), cls=Message, label="UI Rendering")
G.add((robot_class, git_repo), cls=Message, label="Version Control")

# Create final graph
final_graph = Graphviz()
final_graph.attr(rankdir="TD")
final_graph.attr(fontname="Arial")
final_graph.attr(rank="split")
final_graph.attr("simulation_brain", color="blue", fontcolor="black", penwidth="2")
final_graph.attr("unity_layer", color="green", fontcolor="black", penwidth="2")
final_graph.attr("cloud_infra", color="purple", fontcolor="black", penwidth="2")
final_graph.attr("hardware", color="gray", fontcolor="black", penwidth="2")

# Add main nodes
final_graph.add_node(robot_core)
final_graph.add_node(sim_engine)
final_graph.add_node(robot_class)
final_graph.add_node(ik_solver)
final_graph.add_node(ocr_pipeline)
final_graph.add_node(classification)
final_graph.add_node(unity_assets)
final_graph.add_node(web_dashboard)
final_graph.add_node(cloud_stt)
final_graph.add_node(firebase_db)
final_graph.add_node(git_repo)
final_graph.add_node(web_backend)
final_graph.add_node(robot_terminal)

# Add edges with labels
final_graph.add_edge(robot_core, sim_engine, label="Init & Loop", fontcolor="black")
final_graph.add_edge(sim_engine, robot_class, label="Control", fontcolor="black")
final_graph.add_edge(robot_class, ocr_pipeline, label="Vision Input", fontcolor="black")
final_graph.add_edge(ocr_pipeline, classification, label="Parse Data", fontcolor="black")
final_graph.add_edge(classification, robot_class, label="Decision", fontcolor="black")
final_graph.add_edge(robot_class, robot_terminal, label="Actuation", fontcolor="black")
final_graph.add_edge(robot_core, cloud_stt, label="Voice Cmd", fontcolor="black")
final_graph.add_edge(robot_class, firebase_db, label="Sync State", fontcolor="black")
final_graph.add_edge(web_dashboard, cloud_stt, label="Voice Cmd", fontcolor="black")
final_graph.add_edge(cloud_stt, firebase_db, label="Speech Processing", fontcolor="black")
final_graph.add_edge(firebase_db, web_dashboard, label="Real-time Update", fontcolor="black")
final_graph.add_edge(unity_assets, web_dashboard, label="UI Rendering", fontcolor="black")
final_graph.add_edge(robot_class, git_repo, label="Version Control", fontcolor="black")

# Add notes for architectural context
final_graph.add_note("Physics & IK", pos=(-0.5, 1.0))
final_graph.add_note("Vision & NLP", pos=(-0.5, 0.8))
final_graph.add_note("Hybrid Simulation", pos=(-0.5, 0.6))
final_graph.add_note("Cloud Integration", pos=(-0.5, 0.4))

# Final output
print(final_graph.source)