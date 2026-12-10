from diagrams import Cloud, Database, Shape, Message, Graphviz
from diagrams.aws.iot import IotThingsGraph, IotDeviceGateway
from diagrams.gcp.cloudfunctions import CloudFunction
from diagrams.firebase import RealtimeDatabase
from diagrams.onprem.vcs import Git
from diagrams.onprem.container import KubernetesPod
from diagrams.programming.language import Python, JavaScript, Csharp
from diagrams.programming.flowchart import StartEnd, Decision, Process

# Define clusters for different architectural domains
simulation_brain = Cluster("Simulation Core (CoppeliaSim)", "dashed")
unity_layer = Cluster("Visualization & UI (Unity)", "dashed")
cloud_infra = Cluster("Cloud Infrastructure (GCP/Firebase)", "dashed")
hardware = Cluster("Hardware & 3D Components", "dashed")

# Define nodes
robot_core = Python("main.py")
sim_engine = Python("sim.py")
robot_class = Python("robot.py")
ik_solver = Python("cinematica_inversa.ipynb")
ocr_pipeline = Python("OCR_Lite.py")
classification = Python("LettersNumbersClassification.py")
unity_assets = Shape("warehouse_simulation_export.unitypackage")
web_dashboard = Shape("index.html")
cloud_stt = Cloud("Google Cloud Functions")
firebase_db = Database("Firebase Realtime Database")
git_repo = Git("abel-gr_warehouse-robot")
web_backend = JavaScript("js")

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
robot_core >> hardware

# Integration
robot_core >> cloud_stt
robot_class >> firebase_db
web_dashboard >> cloud_stt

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

# Add relationships
G.add((robot_core, sim_engine), cls=Message, label="Init & Loop")
G.add((sim_engine, robot_class), cls=Message, label="Control")
G.add((robot_class, ocr_pipeline), cls=Message, label="Vision Input")
G.add((ocr_pipeline, classification), cls=Message, label="Parse Data")
G.add((classification, robot_class), cls=Message, label="Decision")
G.add((robot_class, hardware), cls=Message, label="Actuation")
G.add((unity_assets, web_dashboard), cls=Message, label="UI Rendering")
G.add((robot_core, cloud_stt), cls=Message, label="Voice Cmd")
G.add((robot_class, firebase_db), cls=Message, label="Sync State")
G.add((web_dashboard, cloud_stt), cls=Message, label="Voice Cmd")
G.add((cloud_stt, firebase_db), cls=Message, label="Speech Processing")
G.add((firebase_db, web_dashboard), cls=Message, label="Real-time Update")
G.add((robot_class, git_repo), cls=Message, label="Version Control")

# Create final graph
final_graph = Graphviz()
final_graph.attr(rankdir="TD")
final_graph.attr(fontname="Arial")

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

# Add edges with labels
final_graph.add_edge(robot_core, sim_engine, label="Init & Loop")
final_graph.add_edge(sim_engine, robot_class, label="Control")
final_graph.add_edge(robot_class, ocr_pipeline, label="Vision Input")
final_graph.add_edge(ocr_pipeline, classification, label="Parse Data")
final_graph.add_edge(classification, robot_class, label="Decision")
final_graph.add_edge(robot_class, firebase_db, label="Sync State")
final_graph.add_edge(web_dashboard, cloud_stt, label="Voice Cmd")
final_graph.add_edge(cloud_stt, firebase_db, label="Speech Processing")
final_graph.add_edge(firebase_db, web_dashboard, label="Real-time Update")
final_graph.add_edge(unity_assets, web_dashboard, label="UI Rendering")
final_graph.add_edge(robot_class, git_repo, label="Version Control")

# Add notes for architectural context
final_graph.add_note("Physics & IK", pos=(-0.5, 1.0))
final_graph.add_note("Vision & NLP", pos=(-0.5, 0.8))
final_graph.add_note("Hybrid Simulation", pos=(-0.5, 0.6))
final_graph.add_note("Cloud Integration", pos=(-0.5, 0.4))

# Final output
print(final_graph.source)