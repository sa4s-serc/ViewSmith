from diagrams import Block, Cluster, Diagram
from diagrams.aws.compute import EC2, Lambda
from diagrams.aws.network import APIGateway, ApplicationLoadBalancer, CloudFront
from diagrams.aws.storage import S3, SQS
from diagrams.programming.framework import Spring
from diagrams.onprem.network import Nginx
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import MySQL
from diagrams.programming.language import Python, Java, Go
from diagrams.onprem.security import Firewall
from diagrams.gcp.compute import GKE
from diagrams.k8s.compute import Pod
from diagrams.k8s.network import Service
from diagrams.generic import API

# Define Styles
box_style = {"fill": "white", "stroke": "black", "stroke_width": 2}
arrow_style = {"color": "black", "penwidth": 2}
highlight_style = {"fill": "lightblue", "stroke": "blue", "stroke_width": 3}

# Define Blocks
# External Clients
clients = Block("External Clients", [
    {"name": "HTTP Client (Java/Python/Go)", "class": "Client", "attrs": box_style},
])

# Edge Layer (Gateway)
edge_layer = Block("Edge Layer", [
    {"name": "CloudFront / CDN", "class": "CloudFront", "attrs": box_style},
    {"name": "API Gateway", "class": "APIGateway", "attrs": box_style},
    {"name": "Nginx (Reverse Proxy)", "class": "Nginx", "attrs": box_style},
])

# Core Gateway Services
core_gateway = Block("RocketMQ Gateway Core (Spring Boot)", [
    {"name": "Netty Gateway Server", "class": "Spring", "attrs": box_style},
    {"name": "ProducerManager", "class": "Spring", "attrs": box_style},
    {"name": "ConsumerManager", "class": "Spring", "attrs": box_style},
    {"name": "Service Base (Lifecycle)", "class": "Spring", "attrs": box_style},
])

# Internal Components (Pools & Managers)
internal_pools = Block("Internal Pools & Managers", [
    {"name": "Producer Pool (Per App)", "class": "Spring", "attrs": box_style},
    {"name": "Subscription Registry", "class": "Spring", "attrs": box_style},
    {"name": "Callback Executor", "class": "Spring", "attrs": box_style},
])

# Message Bus (RocketMQ)
message_bus = Block("Message Bus", [
    {"name": "RocketMQ NameServer", "class": "Kafka", "attrs": box_style},
    {"name": "RocketMQ Broker", "class": "Kafka", "attrs": box_style},
])

# External Consumers
external_consumers = Block("External Consumers", [
    {"name": "Application A (Pull/Push)", "class": "EC2", "attrs": box_style},
    {"name": "Application B (Microservice)", "class": "GKE", "attrs": box_style},
    {"name": "Legacy System", "class": "EC2", "attrs": box_style},
])

# Infrastructure & Data
infra = Block("Infrastructure & Data", [
    {"name": "Data Store / DB", "class": "MySQL", "attrs": box_style},
    {"name": "Backend Queue (Fallback)", "class": "RabbitMQ", "attrs": box_style},
])

# Diagram Layout
with Diagram("RocketMQ HTTP Gateway Architecture", show=False):
    # Client to Edge
    clients >> edge_layer
    
    # Edge to Core Gateway
    edge_layer >> core_gateway
    
    # Core Gateway to Internal Pools
    core_gateway >> internal_pools
    
    # Core Gateway to Message Bus
    core_gateway >> message_bus
    
    # Core Gateway to External Consumers (Push)
    core_gateway >> external_consumers
    
    # Message Bus to External Consumers (Pull)
    message_bus >> external_consumers
    
    # External Consumers to Data
    external_consumers >> infra
    
    # Feedback Loop for Subscription
    external_consumers <--> core_gateway

# Add Specific Connections for clarity
core_gateway["Netty Gateway Server"] >> edge_layer["API Gateway"]
core_gateway["ProducerManager"] >> message_bus["RocketMQ Broker"]
core_gateway["ConsumerManager"] >> message_bus["RocketMQ Broker"]
internal_pools["Producer Pool (Per App)"] >> message_bus["RocketMQ Broker"]
internal_pools["Callback Executor"] >> external_consumers

# Highlight Key Patterns
edge_layer["API Gateway"] = APIGateway("HTTP Gateway", fill="lightyellow", stroke="orange", stroke_width=3)
core_gateway["Netty Gateway Server"] = Spring("Gateway Server", fill="lightgreen", stroke="darkgreen", stroke_width=3)
message_bus["RocketMQ Broker"] = Kafka("MQ Broker", fill="pink", stroke="magenta", stroke_width=3)