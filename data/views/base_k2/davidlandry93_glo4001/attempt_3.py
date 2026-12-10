from graphviz import Digraph

dot = Digraph(
    name="GLO4001_Robotics_Architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white", "labelloc": "t"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

style = {
    "robot":      {"label": "Kobuki Mobile Robot", "fontsize": "11", "fillcolor": "#d6eaf8"},
    "hardware":   {"label": "Sensors", "fontsize": "10", "fillcolor": "#d5f5e3"},
    "ros":        {"label": "ROS Indigo (Ubuntu)", "fontsize": "10", "fillcolor": "#fadbd8"},
    "bridge":     {"label": "ROS Bridge", "fontsize": "10", "fillcolor": "#f9e79f"},
    "ws":         {"label": "WebSocket (port 9090)", "fontsize": "9", "fillcolor": "#f5b7b1"},
    "robmob":     {"label": "robmob/ Python Package", "fontsize": "10", "fillcolor": "#eaf2f8"},
    "sensor":     {"label": "Sensor Abstraction", "fontsize": "9", "fillcolor": "#e8daef"},
    "command":    {"label": "Command Pattern (2-step send)", "fontsize": "9", "fillcolor": "#d4e34f"},
    "icp":        {"label": "ICP SLAM (icp.py / icp_orig.py)", "fontsize": "9", "fillcolor": "#f8cecc"},
    "geometry":   {"label": "geometry.py (Circle-Circle)", "fontsize": "9", "fillcolor": "#d9d9d9"},
    "pointcloud": {"label": "PointCloud Export (.pot/.bin/.hrc)", "fontsize": "9", "fillcolor": "#d5f5e3"},
    "viewer":     {"label": "Potree Viewer (Browser)", "fontsize": "9", "fillcolor": "#d4e34f"},
    "viewerjs":   {"label": "three.js / CesiumJS", "fontsize": "9", "fillcolor": "#fadbd8"},
    "workers":    {"label": "Web Workers (WASM/laz-perf)", "fontsize": "9", "fillcolor": "#e8daef"},
    "notebooks":  {"label": "Jupyter Notebooks (Labs 0-7)", "fontsize": "9", "fillcolor": "#d6eaf8"},
    "server":     {"label": "ROS Launch Files", "fontsize": "9", "fillcolor": "#fadbd8"},
    "fleet":      {"label": "Fleet Scripts (15 robots)", "fontsize": "9", "fillcolor": "#f5b7b1"},
    "data":       {"label": "point_cloud/data/", "fontsize": "9", "fillcolor": "#d5f5e3"},
}

def node(name, **attrs):
    node_attrs = dict(style.get(name, {}))
    node_attrs.update(attrs)
    dot.node(name, **node_attrs)

node("Robot", style="robot")
node("Hardware", style="hardware")
node("ROS", style="ros")
node("Bridge", style="bridge")
node("WS", style="ws")
node("robmob", style="robmob")
node("Sensor", style="sensor")
node("Command", style="command")
node("ICP", style="icp")
node("Geometry", style="geometry")
node("PointCloud", style="pointcloud")
node("Viewer", style="viewer")
node("ViewerJS", style="viewerjs")
node("Workers", style="workers")
node("Notebooks", style="notebooks")
node("Server", style="server")
node("Fleet", style="fleet")
node("Data", style="data")

dot.edge("Hardware", "ROS", style="dashed", color="#2c3e50", label="drivers")
dot.edge("ROS", "Bridge", style="solid", color="#c0392b", label="/mobile_base, /scan, /camera")
dot.edge("Bridge", "WS", style="dashed", color="#c0392b", label="JSON protocol")
dot.edge("WS", "robmob", style="bold", color="#1a5276", label="ws://robot_ip:9090")
dot.edge("robmob", "Sensor", style="dashed", color="#7d3c98", label="template-method ring buffers")
dot.edge("robmob", "Command", style="dashed", color="#1e8449", label="max 0.4 m/s, 1.8 rad/s")
dot.edge("robmob", "ICP", style="solid", color="#922b21", label="Procrustes/Kabsch")
dot.edge("robmob", "PointCloud", style="solid", color="#117a65", label="z-rotation transform")
dot.edge("PointCloud", "Data", style="solid", color="#117a65", label="export .pot/.bin/.hrc")
dot.edge("Data", "Viewer", style="solid", color="#117a65", label="load octree")
dot.edge("Viewer", "ViewerJS", style="solid", color="#c0392b", label="rendering")
dot.edge("ViewerJS", "Workers", style="dashed", color="#7d3c98", label="WASM/laz-perf")
dot.edge("Notebooks", "robmob", style="dashed", color="#2c3e50", label="drive/calibrate")
dot.edge("Notebooks", "ICP", style="dashed", color="#2c3e50", label="blind nav")
dot.edge("Server", "ROS", style="dashed", color="#c0392b", label="launch files")
dot.edge("Fleet", "Server", style="dashed", color="#c0392b", label="SSH deploy")

dot.node("Legend", shape="note", fillcolor="white", style="filled", fontsize="9",
         label="Scope: Entire system\n- Layered: Transport > Sensors > Commands > Localization > Visualization\n- Client-Server: Browser viewer consumes Python exports\n- Offline-first: Potree/three.js/Cesium fully vendored\n- Fleet: 15 robots (192.168.0.100-114)")

dot.render(filename="GLO4001_Architecture.png", format="png", cleanup=True)