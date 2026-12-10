from diagrams import Cluster, Diagram, Node
from diagrams.generic import Custom
from diagrams.programming import Python, C, Cpp

# Define the architectural view
diagram = Diagram("FudanOCR Hybrid Architecture View", show=False)

# Define Python Layer Nodes
python_orch = Node("Python Layer (Orchestration)", shape="cylinder", style="fill,#e6e6e6", left="1")
python_layer = Cluster("Python Control Plane",
    Node("data/build.py (Factory)", shape="box", style="fill,#d4e6f1"),
    Node("engine/trainer.py (Template)", shape="box", style="fill,#d4e6f1"),
    Node("model/modelDict.py (Registry)", shape="folder", style="fill,#d4e6f1"),
    Node("config/*.yaml", shape="doc", style="fill,#d4e6f1")
)

# Define Cython/C++ Layer Nodes
cython_nms = Node("Cython NMS (NMS/Buffer)", shape="cylinder", style="fill,#ffffcc", left="2", height="0.8")
cuda_kernel = Node("CUDA Kernel (IoU/Geometry)", shape="cylinder", style="fill,#e6ccff", left="3", height="0.8")
cpp_core = Node("C++ Core (CNN/RNN)", shape="folder", style="fill,#e6ccff", left="2.5")

# Define Model Clusters
det_cluster = Cluster("Text Detection Models",
    Node("EAST/LSN", shape="box", style="fill,#ffcccc"),
    Node("TextSnake/MORAN", shape="box", style="fill,#ffcccc"),
    Node("Capsule/CAPSOCR", shape="box", style="fill,#ffcccc"),
    Node("PixelLink", shape="box", style="fill,#ffcccc")
)
rec_cluster = Cluster("Text Recognition Models",
    Node("CRNN", shape="box", style="fill,#ccccff"),
    Node("DAN/AON", shape="box", style="fill,#ccccff"),
    Node("RARE/MORAN", shape="box", style="fill,#ccccff")
)
sr_cluster = Cluster("Super-Resolution",
    Node("SRCNN/SRResNet", shape="box", style="fill,#ccffcc"),
    Node("UnitNet", shape="box", style="fill,#ccffcc")
)

# Define Data & Infra Nodes
lmdb = Node("LMDB Storage", shape="database", style="fill,#ffebcc", width="0.5")
transform = Node("Data Transforms", shape="process", style="fill,#ffebcc", width="0.5")
eval_demo = Node("Evaluation & Demo", shape="server", style="fill,#ccffcc", width="0.5")

# Draw nodes
diagram += python_orch
diagram += python_layer
diagram += cython_nms
diagram += cuda_kernel
diagram += cpp_core
diagram += det_cluster
diagram += rec_cluster
diagram += sr_cluster
diagram += lmdb
diagram += transform
diagram += eval_demo

# Draw connections using proper syntax
# Hybrid Execution Strategy: Python -> Cython -> CUDA
diagram + python_layer -> cython_nms
diagram + cython_nms -> cuda_kernel

# Data Flow: Data -> Python -> Models -> Evaluation
diagram + lmdb -> transform
diagram + transform -> python_layer
diagram + python_layer -> det_cluster
diagram + python_layer -> rec_cluster
diagram + python_layer -> sr_cluster

# Model Output to Evaluation
diagram + det_cluster -> eval_demo
diagram + rec_cluster -> eval_demo

# Component Communication: Cython/C++ interacting with CUDA
diagram + cpp_core -> cuda_kernel
diagram + cpp_core -> cython_nms

# Styling
diagram.style = "fontsize=12, node[fontcolor=black]"

# Output
diagram.write_png(output="fudanocr_architecture_view.png")

# Display
diagram.show()