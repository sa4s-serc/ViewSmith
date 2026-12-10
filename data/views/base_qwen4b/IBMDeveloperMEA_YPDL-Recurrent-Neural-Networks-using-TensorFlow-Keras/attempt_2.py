from diagrams import CLD
from diagrams.cloud import Cloud
from diagrams.cloud.concept import DataCenter
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Action
from diagrams.programming.flowchart import InputOutput
from diagrams.k8s import K8S
from diagrams.onprem import OnPrem
from diagrams.onprem.iac import Terraform
from diagrams.onprem.database import MongoDB
from diagrams.programming.framework import Python
from diagrams.onprem.vcs import Git
from diagrams.programming.framework import TensorFlow

# Define the diagram style and title
cld = CLD("RNN Language Modeling Architecture")

# Create Nodes
# The primary interface is the Notebook which orchestrates the pipeline
notebook = Process("PTBModel.ipynb")

# Data Loading Component
reader_script = Action("reader.py")
dataset = InputOutput("PTB Dataset (Train/Val/Test)")
# Notebooks act as the interface to the data reader
cld.add(notebook, reader_script, style="solid")
cld.add(reader_script, dataset, style="solid")

# The Core Model Architecture (Represented as a Process/Module)
# The architecture describes a Stacked LSTM with stateful behavior
lstm_model = Process("PTBModel (Stacked LSTM)")
# Embedding Layer
embedding_layer = Action("Embedding Layer (200-dim)")
# LSTM Layer
lstm_layer = Action("Stateful LSTM (2x256/128)")
# Output Layer
output_layer = Action("Dense + Softmax (10k vocab)")

# Internal Model Components connecting to the main process
cld.add(lstm_model, embedding_layer, style="solid")
cld.add(lstm_model, lstm_layer, style="solid")
cld.add(lstm_model, output_layer, style="solid")

# Training and Inference Flow
# Training Loop with Manual Gradient Computation
training_loop = Process("run_one_epoch (Manual Gradient)")
learning_rate_scheduler = Action("Dynamic LR Scheduler")
optimizer = Action("SGD with Gradient Clipping")
metrics = InputOutput("Perplexity & WPS")

# Connections within the training logic
cld.add(notebook, training_loop, style="solid")
cld.add(training_loop, learning_rate_scheduler, style="solid")
cld.add(training_loop, optimizer, style="solid")
cld.add(training_loop, metrics, style="solid")

# Data Preprocessing Context
preprocessor = Action("Tokenization & Mapping (Vocab=10k)")
cld.add(notebook, preprocessor, style="solid")
cld.add(preprocessor, dataset, style="solid")

# External Dependencies (Libraries)
tf_env = Cloud("TensorFlow 2.x Environment")
python_env = Cloud("Python 3.7+ Environment")
cld.add(tf_env)
cld.add(python_env)

# Infrastructure Context (Original Deployment Context)
watson_cloud = Cloud("IBM Watson Studio")
local_cloud = Cloud("Local Environment")
k8s_cluster = K8S("Local K8s Cluster (Optional)")

# Connections to Environment
cld.add(notebook, tf_env, style="solid")
cld.add(notebook, python_env, style="solid")
cld.add(notebook, watson_cloud, style="dashed")
cld.add(notebook, local_cloud, style="dashed")
cld.add(local_cloud, k8s_cluster, style="dashed")

# Start and End points for the overall flow
start_node = StartEnd("Start: Load Data")
end_node = StartEnd("End: Epoch Complete")

cld.add(start_node)
cld.add(end_node)

# Connect Start to Data Load
cld.add(start_node, dataset, style="solid")
cld.add(dataset, end_node, style="solid")

# Show the diagram
cld.show(filename="rnn_architecture_view")