from diagrams import Block, Cluster, Diagram
from diagrams.programming.language import Python, Java
from diagrams.programming.framework import Spring
from diagrams.onprem.network import Nginx
from diagrams.onprem.queue import Kafka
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
    {"name": "HTTP Clients (Java/Python/Go)", "class": "API", "attrs": box_style},
])

# Transport Layer (Netty/HTTP)
transport_layer = Block("Transport Layer (Netty)", [
    {"name": "Netty Gateway Server", "class": "Spring", "attrs": box_style},
    {"name": "RequestDecoder", "class": "Spring", "attrs": box_style},
    {"name": "ResponseEncoder", "class": "Spring", "attrs": box_style},
    {"name": "GatewayLoggingHandler", "class": "Spring", "attrs": box_style},
])

# Core Business Logic Layer
core_logic = Block("Core Business Logic (Spring Boot)", [
    {"name": "ProducerManager", "class": "Spring", "attrs": box_style},
    {"name": "ConsumerManager", "class": "Spring", "attrs": box_style},
    {"name": "Service (Lifecycle Base)", "class": "Spring", "attrs": box_style},
    {"name": "Subscription Registry", "class": "Spring", "attrs": box_style},
])

# Internal Components (Pools & Processing)
internal_components = Block("Internal Components", [
    {"name": "Producer Pool (Per App Singleton)", "class": "Spring", "attrs": box_style},
    {"name": "ProduceMessageProcessor", "class": "Spring", "attrs": box_style},
    {"name": "HttpMessageListenerConcurrently", "class": "Spring", "attrs": box_style},
    {"name": "Callback Executor", "class": "Spring", "attrs": box_style},
])

# Message Bus (RocketMQ)
message_bus = Block("Message Bus (RocketMQ)", [
    {"name": "NameServer", "class": "Kafka", "attrs": box_style},
    {"name": "Broker", "class": "Kafka", "attrs": box_style},
])

# External Consumers
external_consumers = Block("External Consumers", [
    {"name": "Application A", "class": "Pod", "attrs": box_style},
    {"name": "Application B", "class": "Pod", "attrs": box_style},
    {"name": "Legacy System", "class": "Nginx", "attrs": box_style},
])

# Diagram Layout
with Diagram("RocketMQ HTTP Gateway Architecture", show=False):
    # Client to Transport Layer
    clients >> transport_layer
    
    # Transport Layer to Core Logic
    transport_layer >> core_logic
    
    # Core Logic to Internal Components
    core_logic >> internal_components
    
    # Core Logic to Message Bus (Producer Side)
    core_logic >> message_bus
    
    # Internal Producer Pool to Message Bus
    internal_components["Producer Pool (Per App Singleton)"] >> message_bus
    
    # Message Bus to External Consumers (Pull/Push)
    message_bus >> external_consumers
    
    # Core Logic to External Consumers (Push Callback)
    core_logic >> external_consumers
    
    # Subscription Management (Bidirectional)
    external_consumers <--> core_logic
    
    # Specific Connections for clarity
    transport_layer["Netty Gateway Server"] >> core_logic["ProducerManager"]
    transport_layer["Netty Gateway Server"] >> core_logic["ConsumerManager"]
    core_logic["ConsumerManager"] >> internal_components["HttpMessageListenerConcurrently"]
    internal_components["HttpMessageListenerConcurrently"] >> external_consumers
    internal_components["Callback Executor"] >> external_consumers

# Highlight Key Patterns
transport_layer["Netty Gateway Server"] = Spring("Gateway Server", fill="lightgreen", stroke="darkgreen", stroke_width=3)
core_logic["ProducerManager"] = Spring("Producer Manager", fill="lightyellow", stroke="orange", stroke_width=3)
core_logic["ConsumerManager"] = Spring("Consumer Manager", fill="lightyellow", stroke="orange", stroke_width=3)
message_bus["Broker"] = Kafka("MQ Broker", fill="pink", stroke="magenta", stroke_width=3)