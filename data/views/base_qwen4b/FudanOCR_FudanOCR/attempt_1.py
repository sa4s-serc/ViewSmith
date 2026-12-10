from diagrams import Cluster, Diagram, Node
from diagrams.generic import Custom
import diagrams.awareness as awareness

# Define the architectural view
diagram = Diagram("FudanOCR Architecture View", show=False)

# Define components
python_layer = Custom("Python Layer", "Python", style="fill,#e6e6e6", shape="cylinder")
cython_layer = Custom("Cython Layer", "Cython (NMS, Buffer)", style="fill,#ffffcc", shape="cylinder")
cuda_layer = Custom("CUDA Layer", "CUDA (IoU, Geometry)", style="fill,#e6ccff", shape="cylinder")
model_detection = Custom("Detection Models", "EAST, LSN, TextSnake, Capsule", style="fill,#ffcccc", shape="folder")
model_recognition = Custom("Recognition Models", "CRNN, DAN, AON, RARE", style="fill,#ccccff", shape="folder")
model_sr = Custom("Super-Resolution", "SRCNN, SRResNet, UnitNet", style="fill,#ccffcc", shape="folder")
data_pipeline = Custom("Data Pipeline", "LMDB, Transforms", style="fill,#ffebcc", shape="folder")
config_registry = Custom("Config & Registry", "YAML, modelDict", style="fill,#e0e0e0", shape="folder")
trainer = Custom("Trainer Engine", "engine/trainer.py", style="fill,#ffe6cc", shape="cylinder")
eval_module = Custom("Evaluation", "Evaluation Scripts", style="fill,#ccffcc", shape="cylinder")
demo_client = Custom("Demo Client", "Client-Server Inference", style="fill,#ccffcc", shape="folder")

# Draw nodes
diagram + (python_layer)
diagram + (cython_layer)
diagram + (cuda_layer)
diagram + (model_detection)
diagram + (model_recognition)
diagram + (model_sr)
diagram + (data_pipeline)
diagram + (config_registry)
diagram + (trainer)
diagram + (eval_module)
diagram + (demo_client)

# Draw clusters
cython_cluster = Cluster("Cython/CUDA Integration", cython_layer, cuda_layer)
model_cluster = Cluster("Model Architectures", model_detection, model_recognition, model_sr)
data_cluster = Cluster("Data Infrastructure", data_pipeline, config_registry)

# Replace nodes with clusters
diagram.remove(cython_layer)
diagram.remove(cuda_layer)
diagram.remove(model_detection)
diagram.remove(model_recognition)
diagram.remove(model_sr)
diagram.remove(data_pipeline)
diagram.remove(config_registry)
diagram.remove(trainer)
diagram.remove(eval_module)
diagram.remove(demo_client)

diagram += cython_cluster
diagram += model_cluster
diagram += data_cluster

# Draw connections
# Hybrid Execution Strategy
diagram + (python_layer) -> (cython_layer)
diagram + (cython_layer) -> (cuda_layer)

# Model Registry
diagram + (config_registry) -> (model_detection)
diagram + (config_registry) -> (model_recognition)
diagram + (config_registry) -> (model_sr)

# Data Flow
diagram + (data_cluster) -> (python_layer)
diagram + (python_layer) -> (trainer)

# Training Pipeline
diagram + (trainer) -> (model_detection)
diagram + (trainer) -> (model_recognition)
diagram + (trainer) -> (model_sr)

# Inference Pipeline
diagram + (python_layer) -> (demo_client)
diagram + (demo_client) -> (model_detection)
diagram + (demo_client) -> (model_recognition)

# Evaluation
diagram + (model_detection) -> (eval_module)
diagram + (model_recognition) -> (eval_module)

# Styling
diagram.style = "fontsize=12"

# Output
diagram.write_png(output="fudanocr_architecture_view.png")

# Display
diagram.show()