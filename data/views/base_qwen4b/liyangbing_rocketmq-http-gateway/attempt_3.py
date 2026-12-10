import diagrams.programming.framework as Spring
import diagrams.onprem.network as Netty
import diagrams.onprem.queue as RocketMQ
import diagrams.programming.language as Java
import diagrams.programming.framework as FastJSON
import diagrams.gis.data as Generic

# Define Nodes

# Layer 1: External Clients
clients = Generic.Generic("Web Clients", label="Web Clients (REST API)", shape="cylinder", color="lightblue")

# Layer 2: Gateway Entry Point
gateway = Netty.NettyGateway("Netty Gateway Server", label="NettyGatewayServer (Port: 8888)", shape="cylinder", color="lightgreen")

# Layer 3: Application Framework
spring = Spring.Spring("Spring Application", label="Spring 4.3 IoC Container", color="lightgreen")

# Layer 4: Transport Layer (Netty Handlers)
transport = Netty.NettyClient("Transport Layer", label="Netty Handlers (RequestDecoder/ResponseEncoder)", shape="cylinder", color="lightyellow")

# Layer 5: Core Managers
manager_producer = RocketMQ.Node("Producer Manager", label="ProducerManager", shape="cylinder", color="lightpink")
manager_consumer = RocketMQ.Node("Consumer Manager", label="ConsumerManager", color="lightpink")
monitor_idle = RocketMQ.Node("Idle Monitor", label="IdleProducerMonitorThread", shape="cylinder", color="lightgray")

# Layer 6: Business Logic & Validators
validator = RocketMQ.Node("Request Validator", label="RequestValidator", shape="cylinder", color="lightcoral")
decoder = RocketMQ.Node("Request Decoder", label="RequestDecoder", shape="cylinder", color="lightcyan")
encoder = RocketMQ.Node("Response Encoder", label="ResponseEncoder", shape="cylinder", color="lightcyan")

# Layer 7: External Broker & Systems
broker = RocketMQ.RocketMQ("RocketMQ Broker", label="Apache RocketMQ 4.6.1", shape="cylinder", color="lightgreen")
http_callback = Generic.Generic("Callback Service", label="Consumer Callback Endpoint", shape="cylinder", color="lightyellow")
config = RocketMQ.Node("Gateway Config", label="GatewayConfig", shape="cylinder", color="lightgray")

# Define Connections

# 1. Client -> Gateway Entry (HTTP Push/Pull)
clients >> gateway
gateway << clients

# 2. Gateway Entry -> Transport (Netty Decoding)
gateway >> transport
transport << gateway

# 3. Transport -> Spring Context (Spring Wiring)
transport >> spring
spring << transport

# 4. Spring Context -> Decoder/Encoder/Validator (Component Wiring)
spring >> decoder
spring >> validator
spring >> encoder

# 5. Decoder -> Validator -> Processor (Request Flow)
decoder >> validator
validator >> manager_consumer
validator >> manager_producer

# 6. Producer Manager -> Broker (Message Production)
manager_producer >> broker
broker << manager_producer

# 7. Consumer Manager -> Broker (Message Consumption)
manager_consumer >> broker
broker << manager_consumer

# 8. Idle Monitor -> Producer Manager (Lifecycle Mgmt)
monitor_idle >> manager_producer
manager_producer << monitor_idle

# 9. Consumer Manager -> HTTP Callback (Outbound Push)
manager_consumer >> http_callback
http_callback << manager_consumer

# 10. Configuration Source
config >> spring
spring << config

# 11. Serialization
# Representing FastJSON as the serialization logic node
fastjson = FastJSON.FastJSON("FastJSON", label="JSON Serialization (FastJSON)", shape="cylinder", color="lightyellow")
spring >> fastjson
fastjson << spring

# Style Properties
graph_attr = {
    'rankdir': 'TB',
    'node [shape=box, style=filled, fillcolor=white, fontname="Helvetica"]',
    'edge [fontname="Helvetica"]'
}

# Create Graph
g = diagrams.Diagram("RocketMQ HTTP Gateway Architecture")
g.graph_attr = graph_attr

# Draw relationships
g.edge(clients, gateway, label="HTTP POST", style="dashed")
g.edge(gateway, transport, label="Netty Async I/O")
g.edge(transport, spring, label="Spring IoC")
g.edge(spring, decoder, label="Adapter Pattern")
g.edge(spring, validator, label="Business Rules")
g.edge(spring, encoder, label="Response Encoding")
g.edge(spring, fastjson, label="Serialization")
g.edge(decoder, validator, label="Headers Extraction")
g.edge(validator, manager_consumer, label="Subscription Mgmt")
g.edge(validator, manager_producer, label="Lazy Init")
g.edge(manager_producer, broker, label="Message Production")
g.edge(manager_consumer, broker, label="Message Consumption")
g.edge(manager_consumer, http_callback, label="Callback Trigger")
g.edge(manager_idle, manager_producer, label="Idle Monitoring")
g.edge(config, spring, label="Configuration")