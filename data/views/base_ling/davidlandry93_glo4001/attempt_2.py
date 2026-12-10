from diagrams import Diagram, Node, Edge

d = Diagram("Robomob Robotics & 3D Visualization Framework", show=True)

# Python Robotics Framework
d.add(Node("robmob", "Python Robotics Framework", color="#1f77b4", fillcolor="#1f77b4", shape="box", overflow="visible"))
d.add(Node("robot.py", "Robot State Machine\n& Sensor Integration", color="#1f77b4", fillcolor="#1f77b4", shape="box"))
d.add(Node("sensors.py", "Sensor Abstraction\n(IR, Kinect, Odometer, LiDAR)", color="#1f77b4", fillcolor="#1f77b4", shape="box"))
d.add(Node("geometry.py", "Geometric Transformations\n& Spatial Computations", color="#1f77b4", fillcolor="#1f77b4", shape="box"))
d.add(Node("icp.py", "ICP Algorithm\n(point cloud registration)", color="#1f77b4", fillcolor="#1f77b4", shape="box"))
d.add(Node("point_cloud.py", "Point Cloud Data\n& Transformations", color="#1f77b4", fillcolor="#1f77b4", shape="box"))
d.add(Node("visualization.py", "3D Visualization\nof Robot State", color="#1f77b4", fillcolor="#1f77b4", shape="box"))
d.add(Node("commands.py", "Command Processing\nFactory-style Dispatching", color="#1f77b4", fillcolor="#1f77b4", shape="box"))

# 3D Visualization
d.add(Node("point_cloud/", "3D Visualization", color="#ff7f0e", fillcolor="#ff7f0e", shape="box", overflow="visible"))
d.add(Node("viewer.html", "Potree-based Viewer\nInteractive 3D Navigation", color="#ff7f0e", fillcolor="#ff7f0e", shape="box"))
d.add(Node("Cesium/", "Cesium Integration\n3D Rendering Engine", color="#ff7f0e", fillcolor="#ff7f0e", shape="box"))
d.add(Node("libs/", "Third-party Libraries\nThree.js, proj4, dat-gui", color="#ff7f0e", fillcolor="#ff7f0e", shape="box"))

# Core Math & Geometry
d.add(Node("Core/", "Core Math & Geometry", color="#2ca02c", fillcolor="#2ca02c", shape="box", overflow="visible"))
d.add(Node("Matrix3.js", "3x3 Matrix Operations", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("Matrix4.js", "4x4 Matrix Operations", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("Cartesian3", "Cartesian Coordinates", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("BoundingSphere", "Bounding Sphere", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("AxisAlignedBoundingBox", "Axis-Aligned Bounding Box", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("Quaternion", "Quaternion Transformations", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("Transforms.js", "Transformations", color="#2ca02c", fillcolor="#2ca02c", shape="box"))
d.add(Node("Workers/", "Web Workers\nParallel Computation", color="#2ca02c", fillcolor="#2ca02c", shape="box"))

# Infrastructure
d.add(Node("server/", "Infrastructure", color="#d62728", fillcolor="#d62728", shape="box", overflow="visible"))
d.add(Node("robmob.launch", "Launch Files", color="#d62728", fillcolor="#d62728", shape="box"))
d.add(Node("robot_upstart.sh", "Multi-Robot Orchestration", color="#d62728", fillcolor="#d62728", shape="box"))
d.add(Node("scripts/", "System Administration", color="#d62728", fillcolor="#d62728", shape="box"))
d.add(Node("upgrade_ubuntu.sh", "System Upgrade Scripts", color="#d62728", fillcolor="#d62728", shape="box"))
d.add(Node("poweroff.sh", "Power Control Scripts", color="#d62728", fillcolor="#d62728", shape="box"))
d.add(Node("reboot.sh", "Reboot Scripts", color="#d62728", fillcolor="#d62728", shape="box"))
d.add(Node("to_all_robots.sh", "Distributed Control", color="#d62728", fillcolor="#d62728", shape="box"))

# Jupyter Notebooks
d.add(Node("Notebooks/", "Jupyter Notebooks\n135 Interactive Analyses", color="#9467bd", fillcolor="#9467bd", shape="box", overflow="visible"))
d.add(Node("Laboratoire 0-7.ipynb", "Sensor Integration\n& Movement Analysis", color="#9467bd", fillcolor="#9467bd", shape="box"))
d.add(Node("Analyse déplacement.ipynb", "Displacement Analysis", color="#9467bd", fillcolor="#9467bd", shape="box"))
d.add(Node("Controller.ipynb", "Controller Logic", color="#9467bd", fillcolor="#9467bd", shape="box"))
d.add(Node("FullOdomSensor.ipynb", "Odometer Sensor", color="#9467bd", fillcolor="#9467bd", shape="box"))
d.add(Node("RobotCheckup.ipynb", "Robot Diagnostics", color="#9467bd", fillcolor="#9467bd", shape="box"))

# Data Flow Arrows
d.add(Edge(d.nodes["sensors.py"], d.nodes["point_cloud.py"], "feeds data into", style="dashed", color="#555555"))
d.add(Edge(d.nodes["point_cloud.py"], d.nodes["icp.py"], "registers with", style="dashed", color="#555555"))
d.add(Edge(d.nodes["icp.py"], d.nodes["robot.py"], "drives movement via", style="dashed", color="#555555"))
d.add(Edge(d.nodes["robot.py"], d.nodes["visualization.py"], "visualizes state", style="dashed", color="#555555"))
d.add(Edge(d.nodes["visualization.py"], d.nodes["viewer.html"], "renders via Potree", style="dashed", color="#555555"))
d.add(Edge(d.nodes["visualization.py"], d.nodes["Cesium/"], "renders via Cesium", style="dashed", color="#555555"))

# Style annotations
d.add(Node("Factory Pattern", "Cesium geometry creation\nGeometryPipeline", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Singleton Pattern", "Shared resources\npotreeRenderer, highQualityRenderer", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Observer Pattern", "Event-driven UI updates\nmarker_added, marker_removed", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Strategy Pattern", "Rendering strategies\nSquares, Circles, Interpolation", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Pipeline Pattern", "Data processing stages\n(T→M→I→O→P→z→D→F→_)", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Immutable Data", "Object.freeze & freezeObject", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Worker Pattern", "Heavy computations\noffloaded to Web Workers", color="#e377c2", fillcolor="#e377c2", shape="note"))
d.add(Node("Binary Packing", "PolygonHierarchy\ncompact binary packing", color="#e377c2", fillcolor="#e377c2", shape="note"))

d.render()