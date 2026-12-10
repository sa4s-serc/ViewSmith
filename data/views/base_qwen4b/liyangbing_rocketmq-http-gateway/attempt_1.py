import diagrams.aws.compute as EC2
import diagrams.k8s.controlplane as K8S
import diagrams.k8s.controlplane as K8SWorker
import diagrams.onprem.orchestration as Airflow
import diagrams.programming.framework as Spring
import diagrams.onprem.network as Netty
import diagrams.onprem.queue as RocketMQ

# Define Nodes

# Layer 1: Clients (External)
clients = EC2.Client("Client/Consumer", label="Web Clients / API Users")

# Layer 2: Gateway Server Entry
gateway_entry = Netty.Client("Gateway Entry", label="Netty Gateway Server (HTTP)")

# Layer 3: Spring Application Context
spring_app = Spring.Spring("Spring Context", label="Spring 4.3 IoC Container")

# Layer 4: Transport & Protocol
transport = Netty.Client("Transport Layer", label="Netty Handlers (Request/Response)")

# Layer 5: Core Managers
manager_producer = K8SWorker.Node("Producer Manager", label="ProducerManager", shape="cylinder")
manager_consumer = K8SWorker.Node("Consumer Manager", label="ConsumerManager", shape="cylinder")
manager_idle = K8SWorker.Node("Idle Monitor", label="IdleProducerMonitorThread", shape="cylinder")

# Layer 6: Business Logic
processor = Airflow.Node("Processor", label="Business Logic (Producer/Consumer)", shape="cylinder")
validator = K8SWorker.Node("Request Validator", label="RequestValidator", shape="cylinder")
decoder = K8SWorker.Node("Request Decoder", label="RequestDecoder", shape="cylinder")
encoder = K8SWorker.Node("Response Encoder", label="ResponseEncoder", shape="cylinder")

# Layer 7: External Broker & Systems
broker = RocketMQ.Node("RocketMQ Broker", label="Apache RocketMQ 4.6.1", shape="cylinder")
http_callback = EC2.Client("Callback Service", label="Consumer Callback Endpoint")
config = K8SWorker.Node("Gateway Config", label="GatewayConfig", shape="cylinder")

# Define Connections

# 1. Client -> Gateway Entry (HTTP Push/Pull)
clients << gateway_entry
gateway_entry << clients

# 2. Gateway Entry -> Transport (Netty Decoding)
gateway_entry << transport
transport << gateway_entry

# 3. Transport -> Spring Context (Spring Wiring)
transport << spring_app
spring_app << transport

# 4. Spring Context -> Decoder/Encoder/Validator (Component Wiring)
spring_app << decoder
spring_app << validator
spring_app << encoder

# 5. Decoder -> Validator -> Processor (Request Flow)
decoder >> validator
validator >> processor

# 6. Processor -> Producer Manager (Lazy Init)
processor >> manager_producer
manager_producer << processor

# 7. Processor -> Consumer Manager (Subscription Management)
processor >> manager_consumer
manager_consumer << processor

# 8. Idle Monitor -> Producer Manager (Lifecycle Mgmt)
manager_idle >> manager_producer
manager_idle << manager_producer

# 9. Consumer Manager -> Broker (Subscription/Consumption)
manager_consumer >> broker
broker << manager_consumer

# 10. Processor -> HTTP Callback (Outbound Push)
processor >> http_callback
http_callback << processor

# 11. Broker -> Consumer Manager (Message Arrival Trigger)
broker >> manager_consumer
manager_consumer << broker

# 12. Configuration Source
config >> spring_app
spring_app << config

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
g.edge(clients, gateway_entry, label="HTTP POST", style="dashed")
g.edge(gateway_entry, transport, label="Netty Async I/O")
g.edge(transport, spring_app, label="Spring IoC")
g.edge(spring_app, decoder, label="Adapter Pattern")
g.edge(spring_app, validator, label="Business Rules")
g.edge(spring_app, encoder, label="Response Encoding")
g.edge(decoder, validator, label="Headers Extraction")
g.edge(validator, processor, label="Validation Check")
g.edge(processor, manager_producer, label="Lazy Init")
g.edge(processor, manager_consumer, label="Subscription Mgmt")
g.edge(manager_producer, broker, label="Message Production")
g.edge(manager_consumer, broker, label="Message Consumption")
g.edge(manager_consumer, http_callback, label="Callback Trigger")
g.edge(manager_idle, manager_producer, label="Idle Monitoring")
g.edge(config, spring_app, label="Configuration")