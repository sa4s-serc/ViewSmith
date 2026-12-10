from diagrams import Block, Cluster, Diagram, Relationship
from diagrams.programming.language import Python
from diagrams.programming.framework import Spring
from diagrams.generic import API, Database, Server, Process
from diagrams.onprem.network import Nginx
from diagrams.onprem.queue import Kafka
from diagrams.onprem.ci import Jenkins

# Define Styles
box_style = {"fill": "white", "stroke": "black", "stroke_width": 1}
highlight_style = {"fill": "lightblue", "stroke": "darkblue", "stroke_width": 2}
rocketmq_style = {"fill": "lightyellow", "stroke": "orange", "stroke_width": 2}

# Create Clusters for logical grouping
with Diagram("RocketMQ HTTP Gateway Architecture", show=False, direction="LR"):

    # Cluster 1: External World
    external_world = Cluster("External World", [
        Block("HTTP Clients", [
            {"name": "Java/Python/Go Clients", "class": API, "attrs": box_style},
        ]),
        Block("External Consumers", [
            {"name": "App A", "class": Server, "attrs": highlight_style},
            {"name": "App B", "class": Server, "attrs": highlight_style},
            {"name": "Legacy System", "class": Nginx, "attrs": highlight_style},
        ]),
    ])

    # Cluster 2: Transport Layer (Netty)
    transport_layer = Cluster("Transport Layer (Netty)", [
        Block("Gateway Server", [
            {"name": "Netty Gateway Server", "class": Spring, "attrs": box_style},
            {"name": "RequestDecoder", "class": Spring, "attrs": box_style},
            {"name": "ResponseEncoder", "class": Spring, "attrs": box_style},
            {"name": "GatewayLoggingHandler", "class": Spring, "attrs": box_style},
        ]),
    ])

    # Cluster 3: Core Business Logic
    core_logic = Cluster("Core Business Logic (Spring Boot)", [
        Block("Managers", [
            {"name": "ProducerManager", "class": Spring, "attrs": box_style},
            {"name": "ConsumerManager", "class": Spring, "attrs": box_style},
            {"name": "Service (Lifecycle Base)", "class": Spring, "attrs": box_style},
        ]),
        Block("Processors/Listeners", [
            {"name": "ProduceMessageProcessor", "class": Spring, "attrs": box_style},
            {"name": "HttpMessageListenerConcurrently", "class": Spring, "attrs": box_style},
        ]),
        Block("Utilities", [
            {"name": "Producer Pool (Per App Singleton)", "class": Process, "attrs": box_style},
            {"name": "Subscription Registry", "class": Database, "attrs": box_style},
            {"name": "HttpClients (Callback)", "class": Process, "attrs": box_style},
        ]),
    ])

    # Cluster 4: Message Bus
    message_bus = Cluster("Message Bus (RocketMQ)", [
        Block("RocketMQ Components", [
            {"name": "NameServer", "class": Kafka, "attrs": rocketmq_style},
            {"name": "Broker", "class": Kafka, "attrs": rocketmq_style},
        ]),
    ])

    # Draw Connections
    # 1. Client -> Gateway
    external_world["HTTP Clients"] >> transport_layer["Netty Gateway Server"]
    
    # 2. Gateway -> Core Logic
    transport_layer["Netty Gateway Server"] >> core_logic["ProducerManager"]
    transport_layer["Netty Gateway Server"] >> core_logic["ConsumerManager"]
    
    # 3. Core Logic -> Message Bus (Production Flow)
    core_logic["ProducerManager"] >> message_bus["NameServer"]
    core_logic["ProducerManager"] >> message_bus["Broker"]
    
    # 4. Producer Pool Interaction
    core_logic["ProducerManager"] -- core_logic["Producer Pool (Per App Singleton)"]
    core_logic["Producer Pool (Per App Singleton)"] >> message_bus["Broker"]
    
    # 5. Message Bus -> External Consumers (Push Flow)
    message_bus["Broker"] >> external_world["External Consumers"]
    
    # 6. Consumer Listener -> Callback
    core_logic["ConsumerManager"] >> core_logic["HttpMessageListenerConcurrently"]
    core_logic["HttpMessageListenerConcurrently"] >> core_logic["HttpClients (Callback)"]
    core_logic["HttpClients (Callback)"] >> external_world["External Consumers"]
    
    # 7. Subscription Management (Bidirectional)
    external_world["External Consumers"] <--> core_logic["Subscription Registry"]
    external_world["External Consumers"] <--> core_logic["ConsumerManager"]

    # Annotations for Flow Description
    # Production Flow Note
    note_prod = Relationship(
        "HTTP POST -> RocketMQ Message",
        external_world["HTTP Clients"],
        message_bus["Broker"],
        curved=True
    )
    note_prod.style = {"fill": "white", "stroke": "black", "penwidth": 0.5}

    # Consumption Flow Note
    note_cons = Relationship(
        "RocketMQ Message -> HTTP Callback",
        message_bus["Broker"],
        external_world["External Consumers"],
        curved=True
    )
    note_cons.style = {"fill": "white", "stroke": "black", "penwidth": 0.5}