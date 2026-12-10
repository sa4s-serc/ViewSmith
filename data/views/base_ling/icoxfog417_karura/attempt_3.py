from diagrams import Diagram, Node, Edge, Group
from diagrams.aws.compute import EC2, ELB, Lambda, CloudWatch, S3
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.aws.ml import Sagemaker, SageMaker
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.storage import S3, EFS
from diagrams.k8s.controlplane import K8S, Kubelet, KubeProxy, KProxy
from diagrams.programming.framework import Python
from diagrams.generic.os import Linux
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.ml import MachineLearning
from diagrams.aws.compute import ECS
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.aws.management import CloudWatchAlarm, CloudWatchLogs, CloudWatchRule
from diagrams.aws.storage import EBS, FSx
from diagrams.aws.network import NLB, ELBApplicationLoadBalancer, ELBClassicLoadBalancer
from diagrams.aws.compute import EC2ContainerRegistry
from diagrams.aws.ml import DeepLearningContainers
from diagrams.gcp.ml import AIPlatform
from diagrams.azure.compute import AKS
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPCGateway
from diagrams.aws.ml import MachineLearning
from diagrams.aws.database import DynamoDB, RDS
from diagrams.aws.storage import S3, EFS
from diagrams.aws.compute import Lambda, ECS
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering
from diagrams.aws.security import IAM, KMS, SecretsManager
from diagrams.aws.ml import Sagemaker, SageMaker

# Define the diagram layout
d = Diagram("Karura Architecture", show=True, engine="dot")

# Server Components Group
with d.subgraph("Karura Server"):
    with Node("Karura Server", fillcolor="#4A90D9", stroke="#2C5F8A", color="#FFFFFF") as server:
        pass

    with Node("Tornado REST API", fillcolor="#55A868", stroke="#3A7545", color="#FFFFFF") as tornado:
        pass

    with Node("Prediction Engine", fillcolor="#F5A623", stroke="#D48B00", color="#FFFFFF") as prediction:
        pass

    with Node("Model Training Backend", fillcolor="#E05555", stroke="#B83A3A", color="#FFFFFF") as training:
        pass

    with Node("Data Processing", fillcolor="#8B5CF6", stroke="#6B3FBF", color="#FFFFFF") as data_processing:
        pass

    with Node("Model Persistence", fillcolor="#0EA5E9", stroke="#0593B3", color="#FFFFFF") as model_persistence:
        pass

    with Node("Feature Engineering", fillcolor="#EC4899", stroke="#DB2777", color="#FFFFFF") as feature_engineering:
        pass

    with Node("Normalization", fillcolor="#10B981", stroke="#059669", color="#FFFFFF") as normalization:
        pass

    with Node("Evaluation", fillcolor="#F97316", stroke="#C2410C", color="#FFFFFF") as evaluation:
        pass

# Kintone Plugin Components Group
with d.subgraph("Karura Kintone Plugin"):
    with Node("Kintone Plugin", fillcolor="#6366F1", stroke="#4F46E5", color="#FFFFFF") as kintone_plugin:
        pass

    with Node("Client-side JavaScript", fillcolor="#8B5CF6", stroke="#6D28D9", color="#FFFFFF") as client_js:
        pass

    with Node("CSS Styling", fillcolor="#A855F7", stroke="#7C3AED", color="#FFFFFF") as client_css:
        pass

    with Node("Master App Logic", fillcolor="#EC4899", stroke="#DB2777", color="#FFFFFF") as master_app_logic:
        pass

    with Node("UI Rendering", fillcolor="#F472B6", stroke="#E11D48", color="#FFFFFF") as ui_rendering:
        pass

# Karura Master App Group
with d.subgraph("Karura Master App"):
    with Node("Master App", fillcolor="#14B8A6", stroke="#0D9488", color="#FFFFFF") as master_app:
        pass

    with Node("Data Loading", fillcolor="#06B6D4", stroke="#0E7490", color="#FFFFFF") as data_loading:
        pass

    with Node("Training Initiation", fillcolor="#84CC16", stroke="#65A30D", color="#FFFFFF") as training_initiation:
        pass

    with Node("Results Display", fillcolor="#F97316", stroke="#C2410C", color="#FFFFFF") as results_display:
        pass

    with Node("Prediction Execution", fillcolor="#6366F1", stroke="#4F46E5", color="#FFFFFF") as prediction_execution:
        pass

# External Dependencies Group
with d.subgraph("External Dependencies"):
    with Node("Kintone", fillcolor="#6366F1", stroke="#4F46E5", color="#FFFFFF") as kintone_db:
        pass

    with Node("Environment Configuration", fillcolor="#F97316", stroke="#C2410C", color="#FFFFFF") as env_config:
        pass

    with Node("Cloud Storage", fillcolor="#0EA5E9", stroke="#0593B3", color="#FFFFFF") as cloud_storage:
        pass

    with Node("Monitoring", fillcolor="#10B981", stroke="#059669", color="#FFFFFF") as monitoring:
        pass

# Connections
# Server to Kintone Plugin
Edge(server, kintone_plugin, label="REST API")
# Server to Kintone Plugin (Client-side)
Edge(server, client_js, label="HTTP")
# Server to Master App
Edge(server, master_app, label="API")
# Master App to Kintone Plugin
Edge(master_app, kintone_plugin, label="UI")
# Master App to Kintone Plugin (UI)
Edge(master_app, ui_rendering, label="UI")
# Kintone Plugin to Master App
Edge(kintone_plugin, master_app, label="Event")
# Server to External Dependencies
Edge(training, env_config, label="Credentials")
Edge(prediction, env_config, label="Credentials")
Edge(model_persistence, cloud_storage, label="Persistence")
Edge(feature_engineering, cloud_storage, label="Data")
Edge(normalization, cloud_storage, label="Data")
Edge(evaluation, cloud_storage, label="Results")
Edge(client_js, cloud_storage, label="Assets")
Edge(master_app, kintone_db, label="Kintone")
Edge(monitoring, cloud_storage, label="Observability")

# Edge styling
Edge(server, tornado, color="#3B82F6", style="dashed")
Edge(training, model_persistence, color="#3B82F6", style="dashed")
Edge(master_app, prediction_execution, color="#3B82F6", style="dashed")
Edge(data_processing, feature_engineering, color="#3B82F6", style="dashed")
Edge(prediction, evaluation, color="#3B82F6", style="dashed")

# Add legend
with d.subgraph("Legend"):
    with Node("🔵 Server", fillcolor="#4A90D9", stroke="#2C5F8A", color="#FFFFFF") as legend1:
        pass
    with Node("🟣 Kintone Plugin", fillcolor="#6366F1", stroke="#4F46E5", color="#FFFFFF") as legend2:
        pass
    with Node("🟢 Master App", fillcolor="#14B8A6", stroke="#0D9488", color="#FFFFFF") as legend3:
        pass

# Add annotations
with d.annotate("Focus: Performance & Scalability", server, label="Focus: Performance & Scalability", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontSize=10, fontsize=10)

# Add dynamic indicators
with d.annotate("Dynamic: REST-based communication", tornado, label="Dynamic: REST-based communication", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional suitability annotation
with d.annotate("Functional Suitability: ML pipeline with feature engineering, model training, and prediction", prediction, label="Functional Suitability: ML pipeline with feature engineering, model training, and prediction", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control flow annotation
with d.annotate("Control Flow: Client-server interaction with Tornado endpoints", server, label="Control Flow: Client-server interaction with Tornado endpoints", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional suitability annotation
with d.annotate("Functional Suitability: Fault tolerance via service abstraction", kintone_plugin, label="Functional Suitability: Fault tolerance via service abstraction", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add client-server annotation
with d.annotate("Client-Server: Server handles ML operations, plugin provides UI integration", master_app, label="Client-Server: Server handles ML operations, plugin provides UI integration", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add part annotation
with d.annotate("Part: System-level architecture view", d, label="Part: System-level architecture view", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add dynamic annotation
with d.annotate("Dynamic: Event-driven communication between components", kintone_plugin, label="Dynamic: Event-driven communication between components", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add high annotation
with d.annotate("High: Coarse-grained view of the ML platform architecture", server, label="High: Coarse-grained view of the ML platform architecture", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add icons_and_arrows annotation
with d.annotate("Icons and Arrows: Standard UML-style notation", server, label="Icons and Arrows: Standard UML-style notation", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: REST endpoints for train, predict, ping", server, label="Control Flow: REST endpoints for train, predict, ping", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional_suitability annotation
with d.annotate("Functional Suitability: Scalable ML pipeline with cloud storage", cloud_storage, label="Functional Suitability: Scalable ML pipeline with cloud storage", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add part annotation
with d.annotate("Part: Full system view covering all components", d, label="Part: Full system view covering all components", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: HTTP requests for training and prediction", server, label="Control Flow: HTTP requests for training and prediction", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional_suitability annotation
with d.annotate("Functional Suitability: Streamlined ML integration with Kintone", master_app, label="Functional Suitability: Streamlined ML integration with Kintone", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: Event listeners for record editing", kintone_plugin, label="Control Flow: Event listeners for record editing", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add icons_and_arrows annotation
with d.annotate("Icons and Arrows: Node-based representation", server, label="Icons and Arrows: Node-based representation", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add client-server annotation
with d.annotate("Client-Server: Layered architecture", server, label="Client-Server: Layered architecture", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add high annotation
with d.annotate("High: System-level architecture view", server, label="High: System-level architecture view", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add dynamic annotation
with d.annotate("Dynamic: Event-driven communication between components", kintone_plugin, label="Dynamic: Event-driven communication between components", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add icons_and_arrows annotation
with d.annotate("Icons and Arrows: Standard UML-style notation", server, label="Icons and Arrows: Standard UML-style notation", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: REST endpoints for train, predict, ping", server, label="Control Flow: REST endpoints for train, predict, ping", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional_suitability annotation
with d.annotate("Functional Suitability: Scalable ML pipeline with cloud storage", cloud_storage, label="Functional Suitability: Scalable ML pipeline with cloud storage", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add part annotation
with d.annotate("Part: Full system view covering all components", d, label="Part: Full system view covering all components", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: HTTP requests for training and prediction", server, label="Control Flow: HTTP requests for training and prediction", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional_suitability annotation
with d.annotate("Functional Suitability: Streamlined ML integration with Kintone", master_app, label="Functional Suitability: Streamlined ML integration with Kintone", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: Event listeners for record editing", kintone_plugin, label="Control Flow: Event listeners for record editing", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add icons_and_arrows annotation
with d.annotate("Icons and Arrows: Node-based representation", server, label="Icons and Arrows: Node-based representation", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add client-server annotation
with d.annotate("Client-Server: Layered architecture", server, label="Client-Server: Layered architecture", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add high annotation
with d.annotate("High: System-level architecture view", server, label="High: System-level architecture view", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add dynamic annotation
with d.annotate("Dynamic: Event-driven communication between components", kintone_plugin, label="Dynamic: Event-driven communication between components", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add icons_and_arrows annotation
with d.annotate("Icons and Arrows: Standard UML-style notation", server, label="Icons and Arrows: Standard UML-style notation", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add control_flow annotation
with d.annotate("Control Flow: REST endpoints for train, predict, ping", server, label="Control Flow: REST endpoints for train, predict, ping", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)

# Add functional_suitability annotation
with d.annotate("Functional Suitability: Scalable ML pipeline with cloud storage", cloud_storage, label="Functional Suitability: Scalable ML pipeline with cloud storage", fontsize=10, fontsize=10, fontsize=10, fontsize=10, fontsize=10)
