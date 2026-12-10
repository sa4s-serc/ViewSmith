from diagrams import Cluster, Diagram, Node
from diagrams.generic import Custom
import diagrams.networking as networking

# Define the architectural view
diagram = Diagram("FudanOCR Architecture View", show=False)

# Define components
python_layer = Node("Python Layer (Orchestration)", shape="cylinder", style="fill,#e6e6e6", left="1")
cython_layer = Node("Cython Layer (Bridge)", shape="cylinder", style="fill,#ffffcc", left="2")
cuda_layer = Node("CUDA Layer (Compute Core)", shape="cylinder", style="fill,#e6ccff", left="3")
model_detection = Cluster("Detection Models (Localization)",
    Node("EAST/LSN/Capsule", shape="rect", style="fill,#ffcccc"),
    Node("TextSnake/MORAN", shape="rect", style="fill,#ffcccc"),
    Node("PixelLink/Mask-RRPN", shape="rect", style="fill,#ffcccc")
)
model_recognition = Cluster("Recognition Models (Transcription)",
    Node("CRNN", shape="rect", style="fill,#ccccff"),
    Node("DAN/AON", shape="rect", style="fill,#ccccff"),
    Node("RARE/MORAN", shape="rect", style="fill,#ccccff")
)
model_sr = Cluster("Super-Resolution (Enhancement)",
    Node("SRCNN/SRResNet", shape="rect", style="fill,#ccffcc"),
    Node("UnitNet", shape="rect", style="fill,#ccffcc")
)
data_pipeline = Cluster("Data Infrastructure",
    Node("LMDB Storage", shape="cylinder", style="fill,#ffebcc"),
    Node("Augmentation/Transforms", shape="diamond", style="fill,#ffebcc")
)
config_registry = Cluster("Config & Registry",
    Node("YAML Configs", shape="doc", style="fill,#e0e0e0"),
    Node("modelDict Registry", shape="box", style="fill,#e0e0e0")
)
trainer = Node("Trainer Engine (Template Method)", shape="box", style="fill,#ffe6cc")
eval_module = Node("Evaluation & Demo", shape="box", style="fill,#ccffcc")

# Draw nodes
diagram += python_layer
diagram += cython_layer
diagram += cuda_layer
diagram += model_detection
diagram += model_recognition
diagram += model_sr
diagram += data_pipeline
diagram += config_registry
diagram += trainer
diagram += eval_module

# Draw clusters
data_cluster = Cluster("Data Infrastructure Cluster",
    Node("LMDB Storage", shape="cylinder", style="fill,#ffebcc"),
    Node("Image Preprocessing", shape="rect", style="fill,#ffebcc")
)
model_cluster = Cluster("Model Architectures Cluster",
    Node("Detection Models", shape="folder", style="fill,#ffcccc"),
    Node("Recognition Models", shape="folder", style="fill,#ccccff"),
    Node("SR Models", shape="folder", style="fill,#ccffcc")
)

# Replace plain nodes with clusters where appropriate
diagram.remove(data_pipeline)
diagram.remove(model_detection)
diagram.remove(model_recognition)
diagram.remove(model_sr)
diagram.remove(config_registry)
diagram += data_cluster
diagram += model_cluster

# Draw connections
# Hybrid Execution Strategy
diagram + python_layer -> cython_layer
diagram + cython_layer -> cuda_layer

# Model Registry & Configuration Flow
diagram + config_registry -> model_cluster

# Data Flow
diagram + data_cluster -> python_layer
diagram + python_layer -> trainer

# Training Pipeline
diagram + trainer -> model_cluster

# Inference Pipeline
diagram + python_layer -> eval_module
diagram + eval_module -> model_cluster

# Styling
diagram.style = "fontsize=12"

# Output
diagram.write_png(output="fudanocr_architecture_view.png")

# Display
diagram.show()