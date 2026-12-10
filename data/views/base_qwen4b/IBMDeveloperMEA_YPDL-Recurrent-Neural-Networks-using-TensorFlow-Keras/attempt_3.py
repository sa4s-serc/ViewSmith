from diagrams import CLD
from diagrams.cloud import Cloud
from diagrams.programming.flowchart import StartEnd, Process, Action, InputOutput
from diagrams.onprem import OnPrem
from diagrams.onprem.database import MongoDB
from diagrams.programming.framework import Python
from diagrams.onprem.vcs import Git
from diagrams.programming.framework import TensorFlow

# Define the diagram style and title
cld = CLD("RNN Language Modeling Architecture")

# Create Nodes
# The primary interface is the Jupyter Notebook
notebook = Process("RecurrentNeuralNetworkUsingTensorFlow.ipynb")

# Data Loading Component
reader_script = Action("reader.py")
dataset = InputOutput("Penn Treebank Dataset")

# The Core Model Architecture
model = Process("PTBModel (Stateful LSTM)")
embedding_layer = Action("Embedding Layer (200-dim)")
lstm_layer = Action("Stateful LSTM (2x256->128)")
output_layer = Action("Dense + Softmax (10k vocab)")

# Training Logic
training_loop = Process("run_one_epoch")
gradient_tape = Action("tf.GradientTape")
optimizer = Action("SGD with Gradient Clipping")
lr_scheduler = Action("Dynamic Learning Rate")
metrics = InputOutput("Perplexity & WPS")

# External Dependencies
env = Cloud("TensorFlow 2.x Env")
python_env = Cloud("Python 3.7+ Env")
local_cloud = Cloud("Local Environment")
watson_cloud = Cloud("IBM Watson Studio")

# External Tools
git_repo = Git("GitHub Repository")

# Start and End points
start_node = StartEnd("Start: Load Data")
end_node = StartEnd("End: Epoch Complete")

# Connections: Start -> Data -> Notebook
cld.add(start_node, dataset, style="solid")
cld.add(dataset, notebook, style="solid")

# Notebook -> Model Components (Internal Structure)
cld.add(notebook, model, style="solid")
cld.add(model, embedding_layer, style="dotted")
cld.add(model, lstm_layer, style="dotted")
cld.add(model, output_layer, style="dotted")

# Notebook -> Training Loop
cld.add(notebook, training_loop, style="solid")

# Training Loop -> Internal Components
cld.add(training_loop, gradient_tape, style="solid")
cld.add(training_loop, optimizer, style="solid")
cld.add(training_loop, lr_scheduler, style="dashed")
cld.add(training_loop, metrics, style="solid")

# Data Loading Details
cld.add(notebook, reader_script, style="solid")
cld.add(reader_script, dataset, style="solid")

# Environment & Deployment Context
cld.add(notebook, env, style="dashed")
cld.add(notebook, python_env, style="dashed")
cld.add(notebook, local_cloud, style="dashed")
cld.add(notebook, watson_cloud, style="dashed")

# Version Control
cld.add(notebook, git_repo, style="dashed")

# End Node
cld.add(training_loop, end_node, style="solid")

# Show the diagram
cld.show(filename="rnn_architecture_view")