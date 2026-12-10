from diagrams import Cls, Diagram
from diagrams.aws.general import Client, Server, Node as AWSNode
from diagrams.programming.framework import Python, JavaScript
from diagrams.programming.flowchart import StartEnd as StartEndNode
from diagrams.programming.flowchart import Process as ProcessNode
from diagrams.programming.flowchart import Decision as DecisionNode
from diagrams.programming.flowchart import InputOutput as InputOutputNode
from diagrams.programming.flowchart import Connector as ConnectorNode

# Define the diagram title and context
diagram = Diagram("Karura ML Platform Architecture", show=False)

# Define the layers and their components
# Client Layer
c_plugin = Node("Client Plugin", "karura-kintone/client-plugin", style="rounded")
m_app = Node("Master App", "karura-kintone/master-app", style="rounded")
js_client = Node("JavaScript Client", "karura-kintone/client-plugin/karura.client.js", style="dashed", color="blue")
js_master = Node("Master App UI", "karura-kintone/master-app", style="dashed", color="blue")
kintone_events = Node("Kintone Events", "kintone.events.on", style="dashed", color="orange")

# API Layer
server = Node("Karura Server", "karura/server", style="rounded", color="green")
api_gateway = Node("Tornado API Gateway", "karura/server/app.py", style="rounded", color="green")

# Core Data & Logic Layer
core = Node("Karura Core", "karura/core", style="rounded", color="green")
run_entry = Node("Entrypoint (run.py)", "karura/run.py", style="rounded", color="green")
config_mgr = Node("Config Manager", "karura/environment.py", style="dashed", color="green")
data_loader = Node("Data Loader", "karura/core/dataset.py", style="dashed", color="green")
field_manager = Node("Field Manager", "karura/core/field_manager.py", style="dashed", color="green")
feature_builder = Node("Feature Builder", "karura/core/feature_builder.py", style="dashed", color="green")
model_builder = Node("Model Builder", "karura/core/model_builder.py", style="dashed", color="green")
model_manager = Node("Model Manager", "karura/core/model_manager.py", style="dashed", color="green")

# Strategy Pattern Node
strategy = Node("Strategy Pattern", "ModelBuilder", style="dashed", color="purple")

# Data Processing Nodes
preprocessing = Node("Preprocessing (Normalize/Encode)", style="rounded", color="blue")
feature_selection = Node("Feature Selection (SelectKBest)", style="rounded", color="blue")
hyperparameter_tuning = Node("Hyperparameter Tuning (GridSearchCV)", style="rounded", color="blue")
model_training = Node("Model Training (SVM/ElasticNet)", style="rounded", color="blue")

# Storage
storage = Node("Model Storage (joblib)", "store/{app_id}/", style="rounded", color="orange")

# Kintone Integration Node
kintone_backend = Node("Kintone Backend", "kintone API", style="rounded", color="orange")

# Add components to the diagram
diagram + "Client Layer" + Cls([
    (StartEndNode, "User (Non-Expert)", "Client Plugin"),
    (c_plugin, "Client Plugin", "Master App"),
    (m_app, "Master App", "JavaScript Client"),
    (js_client, "JavaScript Client", "Kintone Events"),
    (kintone_events, "Kintone Events", "Client Plugin"),
    (kintone_events, "Kintone Events", "Master App"),
])

diagram + "API Layer" + Cls([
    (Server, "Karura Server", "Client Plugin"),
    (api_gateway, "Karura Server", "Client Plugin (Ajax)"),
    (api_gateway, "Karura Server", "Master App (Ajax)"),
])

diagram + "Core Layer" + Cls([
    (Server, "Karura Server", "Config Manager"),
    (Config, "Config Manager", "Data Loader"),
    (Data Loader, "Data Loader", "Kintone Backend"),
    (Data Loader, "Data Loader", "Field Manager"),
    (Field Manager, "Field Manager", "Data Loader"),
    (Field Manager, "Field Manager", "Feature Builder"),
    (Field Manager, "Field Manager", "Preprocessing"),
    (Feature Builder, "Feature Builder", "Feature Selection"),
    (Feature Selection, "Feature Selection", "Preprocessing"),
    (Preprocessing, "Preprocessing", "Hyperparameter Tuning"),
    (Hyperparameter Tuning, "Hyperparameter Tuning", "Model Training"),
    (Model Training, "Model Training", "Strategy Pattern"),
    (Model Training, "Model Training", "Model Manager"),
    (Model Manager, "Model Manager", "Model Storage"),
    (Model Manager, "Model Manager", "Strategy Pattern"),
    (Model Manager, "Model Manager", "Server"),
])

# Add specific Python and JavaScript nodes for detailed components
diagram + "Core Implementation" + Cls([
    (Python, "Core (Python/Tornado)", "run.py"),
    (Python, "run.py", "Config Manager"),
    (Python, "Config Manager", "Data Loader"),
    (Python, "Data Loader", "Field Manager"),
    (Python, "Field Manager", "Feature Builder"),
    (Python, "Feature Builder", "Model Builder"),
    (Python, "Model Builder", "Model Manager"),
    (Python, "Model Manager", "Joblib Storage"),
    (JavaScript, "Client Plugin", "Client Plugin"),
    (JavaScript, "Master App", "Master App"),
])

diagram + "Data Flow" + Cls([
    (Kintone Backend, "Kintone Backend", "Data Loader (Ingestion)"),
    (Data Loader, "Data Loader", "Field Manager (Metadata)"),
    (Field Manager, "Field Manager", "Preprocessing Pipeline"),
    (Preprocessing Pipeline, "Preprocessing Pipeline", "Feature Selection"),
    (Feature Selection, "Feature Selection", "Hyperparameter Tuning"),
    (Hyperparameter Tuning, "Hyperparameter Tuning", "Model Training"),
    (Model Training, "Model Training", "Strategy Pattern (Algorithm Selection)"),
    (Strategy Pattern, "Strategy Pattern", "Model Manager"),
    (Model Manager, "Model Manager", "Model Storage (Persistence)"),
    (Model Manager, "Model Manager", "Server API"),
    (Server API, "Server API", "Client Plugin (Predict)"),
    (Server API, "Server API", "Master App (Train)"),
])