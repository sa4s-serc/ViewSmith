from diagrams import Diagram, Node, Component, Connection, Annotation
from diagrams.aws.compute import EC2, ELB, EC2ContainerService, ECS, Lambda
from diagrams.aws.network import VPC, VPCPeering, VPCFlowLogs, VPCPeering, VPC
from diagrams.aws.security import IAM, SecurityHub
from diagrams.aws.storage import S3, EBS, EFS, RDS
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.integration import SNS, SQS, Kafka
from diagrams.aws.devtools import Codebuild, Codecommit, CodePipeline
from diagrams.k8s.controlplane import K8S, K8SCluster, K8SNode
from diagrams.azure.compute import AKS, VirtualMachine
from diagrams.azure.identity import ManagedIdentity
from diagrams.gcp.compute import GKE
from diagrams.generic.os import Linux

# Diagram setup
d = Diagram("ffunc Architecture", show=False)

# Define components
server = Node("FastCGI Server", classes="server")
worker_pool = Node("Worker Thread Pool", classes="infrastructure")
function_registry = Node("Function Registry", classes="component")
memory_pool = Node("Memory Pool (ffunc_pool)", classes="component")
client = Node("Client (Nginx/Apache)", classes="client")
load_balancer = Node("Load Balancer", classes="infrastructure")
container = Node("Containerized Deployment", classes="infrastructure")

# Define connections
Connection(server, worker_pool, arrow="arrow")
Connection(worker_pool, function_registry, arrow="arrow")
Connection(function_registry, memory_pool, arrow="arrow")
Connection(server, client, arrow="arrow")
Connection(client, load_balancer, arrow="arrow")
Connection(load_balancer, server, arrow="arrow")
Connection(server, container, arrow="arrow")
Connection(container, function_registry, arrow="arrow")

# Add annotations
Annotation("FastCGI Request Handling", location="top", classes="annotation")
Annotation("Dynamic Function Loading", location="bottom", classes="annotation")

# Render the diagram
d.render()