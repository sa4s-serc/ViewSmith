```python
from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import EC2
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs
from diagrams.aws.security import IAM, SecurityHub, SecretsManager
from diagrams.aws.management import CloudWatch, CloudTrail, ConfigService
from diagrams.aws.storage import S3, S3ObjectLambdaAccessPoints
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.iot import IotCore, IotDeviceManagement
from diagrams.aws.database import DynamoDB, Timestream
from diagrams.aws.ml import SageMaker
from diagrams.gcp.ml import AIHub
from diagrams.azure.compute import AKS, ContainerApps
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.network import LoadBalancers, NetworkInterfaces
from diagrams.azure.analytics import EventHub
from diagrams.programming.framework import Django
from diagrams.programming.language import Python, TypeScript
from diagrams.k8s.controlplane import K8s, Kubelet, KProxy
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.database import MongoDB
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.network import Nginx, Istio
from diagrams.aws.ml import Rekognition, SageMakerGroundTruth
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.storage import EBS, EFS
from diagrams.aws.analytics import Kinesis
from diagrams.aws.security import KMS, CertManager
from diagrams.aws.network import ELB, NLB, ALB
from diagrams.aws.enduser import Worklink, Workdocs
from diagrams.aws.management import OpsWorks, SystemsManager
from diagrams.aws.devtools import CLI
from diagrams.aws.integration import MQ
from diagrams.aws.storage import S3Glacier
from diagrams.aws.ml import Textract
from diagrams.aws.database import Aurora
from diagrams.aws.ml import Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Comprehend
from diagrams.aws.ml import Rekognition
from diagrams.aws.network import Route53
from diagrams.aws.compute import ECS, ECR, EKS
from diagrams.aws.network import VPCPeering, VPCFlowLogs
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.network import ELB, NLB
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.security import IAM, SecurityHub
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.iot import IotCore, IotDeviceManagement
from diagrams.aws.database import DynamoDB, Timestream
from diagrams.gcp.ml import AIHub
from diagrams.azure.compute import AKS, ContainerApps
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.network import LoadBalancers, NetworkInterfaces
from diagrams.azure.analytics import EventHub
from diagrams.programming.framework import Django
from diagrams.programming.language import Python, TypeScript
from diagrams.k8s.controlplane import K8s, Kubelet, KProxy
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.database import MongoDB
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.network import Nginx, Istio
from diagrams.aws.ml import Rekognition, SageMakerGroundTruth
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.storage import EBS, EFS
from diagrams.aws.analytics import Kinesis
from diagrams.aws.security import KMS, CertManager
from diagrams.aws.network import ELB, NLB, ALB
from diagrams.aws.enduser import Worklink, Workdocs
from diagrams.aws.management import OpsWorks, SystemsManager
from diagrams.aws.devtools import CLI
from diagrams.aws.integration import MQ
from diagrams.aws.storage import S3Glacier
from diagrams.aws.ml import Textract
from diagrams.aws.database import Aurora
from diagrams.aws.ml import Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Comprehend
from diagrams.aws.ml import Rekognition
from diagrams.aws.network import Route53
from diagrams.aws.compute import ECS, ECR, EKS
from diagrams.aws.network import VPCPeering, VPCFlowLogs
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.network import ELB, NLB
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.security import IAM, SecurityHub
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.iot import IotCore, IotDeviceManagement
from diagrams.aws.database import DynamoDB, Timestream
from diagrams.gcp.ml import AIHub
from diagrams.azure.compute import AKS, ContainerApps
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.network import LoadBalancers, NetworkInterfaces
from diagrams.azure.analytics import EventHub
from diagrams.programming.framework import Django
from diagrams.programming.language import Python, TypeScript
from diagrams.k8s.controlplane import K8s, Kubelet, KProxy
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.database import MongoDB
from diagrams.onprem.ci import GitHubActions
from diagrams.onprem.network import Nginx, Istio
from diagrams.aws.ml import Rekognition, SageMakerGroundTruth
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.storage import EBS, EFS
from diagrams.aws.analytics import Kinesis
from diagrams.aws.security import KMS, CertManager
from diagrams.aws.network import ELB, NLB, ALB
from diagrams.aws.enduser import Worklink, Workdocs
from diagrams.aws.management import OpsWorks, SystemsManager
from diagrams.aws.devtools import CLI
from diagrams.aws.integration import MQ
from diagrams.aws.storage import S3Glacier
from diagrams.aws.ml import Textract
from diagrams.aws.database import Aurora
from diagrams.aws.ml import Polly
from diagrams.aws.ml import Lex
from diagrams.aws.ml import Comprehend
from diagrams.aws.ml import Rekognition
from diagrams.aws.network import Route53
from diagrams.aws.compute import ECS, ECR, EKS
from diagrams.aws.network import VPCPeering, VPCFlowLogs
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.network import ELB, NLB
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.security import IAM, SecurityHub
from diagrams.aws.integration import SNS, SQS, EventBridge
from diagrams.aws.iot import IotCore, IotDeviceManagement
from diagrams.aws.database import DynamoDB, Timestream

# Define the diagram layout
d = Diagram("NodleCode_n1 Architecture", show=False)

# Define nodes
boot_layer = Node("Boot Layer", fillcolor="#AED6F1", highlight=False)
architecture_layer = Node("Architecture Layer", fillcolor="#AED6F1", highlight=False)
driver_layer = Node("Driver Layer", fillcolor="#AED6F1", highlight=False)
ble_stack_layer = Node("BLE Stack Layer", fillcolor="#AED6F1", highlight=False)
application_layer = Node("Application Layer", fillcolor="#AED6F1", highlight=False)

# Device layer
da14531_device = Node("DA14531 Device", fillcolor="#FAD7A1", highlight=False)
da14585_device = Node("DA14585/DA14586 Device", fillcolor="#FAD7A1", highlight=False)

# BLE beacon components
ble_advertising = Node("BLE Beacon Advertising", fillcolor="#F9E79F", highlight=False)
ble_service = Node("BLE Service Characteristics", fillcolor="#F9E79F", highlight=False)
ble_protocol = Node("BLE Communication Protocol", fillcolor="#F9E79F", highlight=False)

# SDK components
sdk_boot = Node("SDK Boot", fillcolor="#D5F5E3", highlight=False)
sdk_architecture = Node("SDK Architecture", fillcolor="#D5F5E3", highlight=False)
sdk_driver = Node("SDK Drivers", fillcolor="#D5F5E3", highlight=False)
sdk_ble_stack = Node("SDK BLE Stack", fillcolor="#D5F5E3", highlight=False)
sdk_application = Node("SDK Application", fillcolor="#D5F5E3", highlight=False)

# Python scripts
python_script = Node("Python Beacon Script", fillcolor="#FAD7A1", highlight=False)

# System initialization
system_init = Node("System Initialization", fillcolor="#FAD7A1", highlight=False)

# Configuration
config = Node("Configuration (user_config.h)", fillcolor="#FAD7A1", highlight=False)

# BLE Profile Callbacks
callback = Node("BLE Profile Callbacks", fillcolor="#FAD7A1", highlight=False)

# Cloud Integration
nodle_cloud = Node("Nodle Cloud IoT", fillcolor="#FAD7A1", highlight=False)

# Communication
communication = Node("Communication (BLE)", fillcolor="#FAD7A1", highlight=False)

# Hardware
hardware = Node("Hardware (ARM Cortex-M0)", fillcolor="#FAD7A1", highlight=False)

# PCB Design
pcb_design = Node("PCB Design (Gerber/NC Drill)", fillcolor="#FAD7A1", highlight=False)

# BOM
bom = Node("Bill of Materials", fillcolor="#FAD7A1", highlight=False)

# Edge definitions
d.edge(boot_layer, architecture_layer, label="defines")
d.edge(architecture_layer, driver_layer, label="defines")
d.edge(driver_layer, ble_stack_layer, label="defines")
d.edge(ble_stack_layer, application_layer, label="defines")
d.edge(boot_layer, hardware, label="initializes")
d.edge(architecture_layer, system_init, label="initializes")
d.edge(driver_layer, config, label="configures")
d.edge(ble_stack_layer, callback, label="calls")
d.edge(callback, ble_advertising, label="implements")
d.edge(callback, ble_service, label="implements")
d.edge(callback, ble_protocol, label="implements")
d.edge(ble_advertising, python_script, label="interacts")
d.edge(ble_service, python_script, label="interacts")
d.edge(ble_protocol, python_script, label="interacts")
d.edge(python_script, nodle_cloud, label="sends data")
d.edge(python_script, hardware, label="sends data")
d.edge(python_script, config, label="sends data")
d.edge(system_init, hardware, label="boots")
d.edge(system_init, sdk_boot, label="boots")
d.edge(system_init, sdk_architecture, label="boots")
d.edge(system_init, sdk_driver, label="boots")
d.edge(system_init, sdk_ble_stack, label="boots")
d.edge(system_init, sdk_application, label="boots")
d.edge(pcb_design, bom, label="creates")
d.edge(pcb_design, hardware, label="manufactures")
d.edge(python_script, nodle_cloud, label="integrates")
d.edge(python_script, hardware, label="integrates")
d.edge(ble_advertising, ble_protocol, label="sends")
d.edge(ble_service, ble_protocol, label="sends")
d.edge(communication, ble_advertising, label="transmits")
d.edge(communication, ble_service, label="transmits")
d.edge(communication, ble_protocol, label="transmits")
d.edge(python_script, nodle_cloud, label="sends")
d.edge(python_script, hardware, label="sends")
d.edge(python_script, config, label="sends")

# Add a cluster for the SDK
with d.subgraph("SDK Cluster"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud
    communication

# Add a cluster for the Device
with d.subgraph("Device Cluster"):
    da14531_device
    da14585_device

# Add a cluster for the BLE Components
with d.subgraph("BLE Components"):
    ble_advertising
    ble_service
    ble_protocol

# Add a cluster for the Cloud
with d.subgraph("Cloud Cluster"):
    nodle_cloud

# Add a cluster for the Python Script
with d.subgraph("Python Script Cluster"):
    python_script

# Add a cluster for the SDK Layer
with d.subgraph("SDK Layer"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud
    communication

# Add a cluster for the Hardware
with d.subgraph("Hardware Cluster"):
    hardware

# Add a cluster for the PCB Design
with d.subgraph("PCB Design Cluster"):
    pcb_design
    bom

# Add a cluster for the Communication
with d.subgraph("Communication Cluster"):
    communication

# Add a cluster for the BLE Components
with d.subgraph("BLE Components Cluster"):
    ble_advertising
    ble_service
    ble_protocol

# Add a cluster for the Cloud
with d.subgraph("Cloud Cluster"):
    nodle_cloud

# Add a cluster for the Python Script
with d.subgraph("Python Script Cluster"):
    python_script

# Add a cluster for the SDK Layer
with d.subgraph("SDK Layer"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud
    communication

# Add a cluster for the Hardware
with d.subgraph("Hardware Cluster"):
    hardware

# Add a cluster for the PCB Design
with d.subgraph("PCB Design Cluster"):
    pcb_design
    bom

# Add a cluster for the Communication
with d.subgraph("Communication Cluster"):
    communication

# Add a cluster for the BLE Components
with d.subgraph("BLE Components Cluster"):
    ble_advertising
    ble_service
    ble_protocol

# Add a cluster for the Cloud
with d.subgraph("Cloud Cluster"):
    nodle_cloud

# Add a cluster for the Python Script
with d.subgraph("Python Script Cluster"):
    python_script

# Add a cluster for the SDK Layer
with d.subgraph("SDK Layer"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud
    communication

# Add a cluster for the Hardware
with d.subgraph("Hardware Cluster"):
    hardware

# Add a cluster for the PCB Design
with d.subgraph("PCB Design Cluster"):
    pcb_design
    bom

# Add a cluster for the Communication
with d.subgraph("Communication Cluster"):
    communication

# Add a cluster for the BLE Components
with d.subgraph("BLE Components Cluster"):
    ble_advertising
    ble_service
    ble_protocol

# Add a cluster for the Cloud
with d.subgraph("Cloud Cluster"):
    nodle_cloud

# Add a cluster for the Python Script
with d.subgraph("Python Script Cluster"):
    python_script

# Add a cluster for the SDK Layer
with d.subgraph("SDK Layer"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud
    communication

# Add a cluster for the Hardware
with d.subgraph("Hardware Cluster"):
    hardware

# Add a cluster for the PCB Design
with d.subgraph("PCB Design Cluster"):
    pcb_design
    bom

# Add a cluster for the Communication
with d.subgraph("Communication Cluster"):
    communication

# Add a cluster for the BLE Components
with d.subgraph("BLE Components Cluster"):
    ble_advertising
    ble_service
    ble_protocol

# Add a cluster for the Cloud
with d.subgraph("Cloud Cluster"):
    nodle_cloud

# Add a cluster for the Python Script
with d.subgraph("Python Script Cluster"):
    python_script

# Add a cluster for the SDK Layer
with d.subgraph("SDK Layer"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud
    communication

# Add a cluster for the Hardware
with d.subgraph("Hardware Cluster"):
    hardware

# Add a cluster for the PCB Design
with d.subgraph("PCB Design Cluster"):
    pcb_design
    bom

# Add a cluster for the Communication
with d.subgraph("Communication Cluster"):
    communication

# Add a cluster for the BLE Components
with d.subgraph("BLE Components Cluster"):
    ble_advertising
    ble_service
    ble_protocol

# Add a cluster for the Cloud
with d.subgraph("Cloud Cluster"):
    nodle_cloud

# Add a cluster for the Python Script
with d.subgraph("Python Script Cluster"):
    python_script

# Add a cluster for the SDK Layer
with d.subgraph("SDK Layer"):
    sdk_boot
    sdk_architecture
    sdk_driver
    sdk_ble_stack
    sdk_application
    system_init
    callback
    python_script
    config
    hardware
    bom
    pcb_design
    nodle_cloud