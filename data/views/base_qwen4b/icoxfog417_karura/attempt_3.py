from diagrams import Diagram
from diagrams.programming.libraries import Python
from diagrams.programming.libraries import Javascript
from diagrams.programming.libraries import Python
from diagrams.programming.libraries import Python
from diagrams.programming.libraries import Python
from diagrams.programming.libraries import Python
from diagrams.programming.libraries import Python
from diagrams.programming.libraries import Python
from diagrams.general import Microservice
from diagrams.general import Client
from diagrams.general import Server
from diagrams.general import Database
from diagrams.general import Cloud
from diagrams.programming.flowchart import StartEnd as StartEndNode
from diagrams.programming.flowchart import Process as ProcessNode
from diagrams.programming.flowchart import Decision as DecisionNode
from diagrams.programming.flowchart import InputOutput as InputOutputNode
from diagrams.programming.flowchart import Connector as ConnectorNode
from diagrams.programming.flowchart import Arrow as ArrowNode
from diagrams.programming.flowchart import Box as BoxNode
from diagrams.programming.flowchart import Rectangle as RectangleNode

with Diagram("Karura ML Platform Architecture", show=True, scale=1.2, box='box', direction='TB'):
    # Define Nodes
    start_node = StartEndNode("Karura Platform", style='double')
    client_plugin = BoxNode("Client Plugin", style='rounded', color='#3498db', label='javascript (UI Layer)')
    master_app = BoxNode("Master App", style='rounded', color='#3498db', label='javascript (Admin UI)')
    kintone_backend = Microservice("Kintone Backend", style='rounded', color='#f1c40f', label='REST API')
    
    server_app = BoxNode("Karura Server", style='rounded', color='#e74c3c', label='Python/Tornado API')
    core_data = BoxNode("Core Data", style='rounded', color='#9b59b6', label='karura/core\n(dataset, field_manager...)')
    store_models = BoxNode("Model Store", style='rounded', color='#16a085', label='joblib\n(store/{app_id}/)')
    
    # Define Connections
    start_node >> client_plugin >> kintone_backend
    start_node >> master_app >> kintone_backend
    
    client_plugin >> server_app
    master_app >> server_app
    
    server_app >> core_data
    core_data >> store_models
    
    # Additional style elements for clarity
    ConnectorNode("Data Extraction Flow") >> client_plugin
    ConnectorNode("Feature Engineering Flow") >> core_data
    ConnectorNode("Model Training Flow") >> server_app
    ConnectorNode("Inference Flow") >> server_app
    
    # Show labels for clarity
    ArrowNode("Data Fetches", start_node, kintone_backend)
    ArrowNode("API Calls", client_plugin, server_app)
    ArrowNode("Admin Config", master_app, server_app)
    ArrowNode("Model Persistence", core_data, store_models)
    ArrowNode("Real-time Inference", server_app, store_models)