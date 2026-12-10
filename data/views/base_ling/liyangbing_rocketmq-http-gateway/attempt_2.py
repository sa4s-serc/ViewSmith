from diagrams import Diagram, Node, Edge
from diagrams.aws.business import A4B
from diagrams.aws.security import ACM
from diagrams.aws.compute import EC2, ELB
from diagrams.aws.network import ALB, VPC, VPCFlowLogs, VPCPeering, VPCRouter, VPCElasticNetworkAdapter, VPCElasticNetworkInterface
from diagrams.aws.ml import DeepLearningAmis, DeepLearningContainers
from diagrams.aws.database import Aurora, RDSInstance
from diagrams.aws.storage import S3, EFS
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.security import IAM, KMS
from diagrams.aws.compute import ECS, Lambda, Fargate
from diagrams.k8s.controlplane import K8S, KProxy
from diagrams.programming.framework import Spring
from diagrams.aws.compute import AutoScaling, EC2ContainerRegistry, ECR, ECS
from diagrams.aws.network import ELB, ALB
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances, EC2SpotInstance
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.compute import Fargate, FargateService
from diagrams.aws.compute import EC2, EC2Instance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster
from diagrams.aws.compute import EC2, EC2Instance, EC2Instances
from diagrams.aws.compute import EC2SpotInstance
from diagrams.aws.compute import EC2ContainerRegistry, ECR
from diagrams.aws.compute import ECS, ECSCluster

d = Diagram("rocketmq-gateway", show=True)

# Core Layer
core = Node("Core", show=False, label="Core\nUtilities, Config, Protocols")
core.style = "#e1f5fe"
core.fill = "#e1f5fe"

# Processor Layer
processor = Node("Processor", show=False, label="Processor\nMessage Handling")
processor.style = "#fff3e0"
processor.fill = "#fff3e0"

# Transport Layer
transport = Node("Transport", show=False, label="Transport\nNetwork I/O")
transport.style = "#e8eaf6"
transport.fill = "#e8eaf6"

# Server Layer
server = Node("Server", show=False, label="Server\nSpring Integration")
server.style = "#f3e5f5"
server.fill = "#f3e5f5"

# Components within Core
gateway_config = Node("GatewayConfig", show=False, label="GatewayConfig")
gateway_config.style = "#bbdefb"
gateway_config.fill = "#bbdefb"

service_base = Node("Service", show=False, label="Service (Lifecycle)")
service_base.style = "#bbdefb"
service_base.fill = "#bbdefb"

url_util = Node("URL", show=False, label="URL Utility")
url_util.style = "#bbdefb"
url_util.fill = "#bbdefb"

http_clients = Node("HttpClients", show=False, label="HttpClients")
http_clients.style = "#bbdefb"
http_clients.fill = "#bbdefb"

named_thread_factory = Node("NamedThreadFactory", show=False, label="NamedThreadFactory")
named_thread_factory.style = "#bbdefb"
named_thread_factory.fill = "#bbdefb"

message_entities = Node("MessageEntity", show=False, label="MessageEntity Hierarchy")
message_entities.style = "#bbdefb"
message_entities.fill = "#bbdefb"

response_status = Node("ResponseStatus", show=False, label="ResponseStatus")
response_status.style = "#bbdefb"
response_status.fill = "#bbdefb"

subscription = Node("Subscription", show=False, label="Subscription")
subscription.style = "#bbdefb"
subscription.fill = "#bbdefb"

# Components within Processor
consumer_manager = Node("ConsumerManager", show=False, label="ConsumerManager")
consumer_manager.style = "#c8e6c9"
consumer_manager.fill = "#c8e6c9"

internal_consumer = Node("InternalConsumer", show=False, label="InternalConsumer")
internal_consumer.style = "#c8e6c9"
internal_consumer.fill = "#c8e6c9"

http_message_listener = Node("HttpMessageListenerConcurrently", show=False, label="HttpMessageListenerConcurrently")
http_message_listener.style = "#c8e6c9"
http_message_listener.fill = "#c8e6c9"

http_executor = Node("HttpExecutor", show=False, label="HttpExecutor")
http_executor.style = "#c8e6c9"
http_executor.fill = "#c8e6c9"

producer_manager = Node("ProducerManager", show=False, label="ProducerManager")
producer_manager.style = "#c8e6c9"
producer_manager.fill = "#c8e6c9"

produce_message_processor = Node("ProduceMessageProcessor", show=False, label="ProduceMessageProcessor")
produce_message_processor.style = "#c8e6c9"
produce_message_processor.fill = "#c8e6c9"

# Components within Transport
netty_gateway_server = Node("NettyGatewayServer", show=False, label="NettyGatewayServer")
netty_gateway_server.style = "#fce4ec"
netty_gateway_server.fill = "#fce4ec"

request_decoder = Node("RequestDecoder", show=False, label="RequestDecoder")
request_decoder.style = "#fce4ec"
request_decoder.fill = "#fce4ec"

response_encoder = Node("ResponseEncoder", show=False, label="ResponseEncoder")
response_encoder.style = "#fce4ec"
response_encoder.fill = "#fce4ec"

gateway_logging_handler = Node("GatewayLoggingHandler", show=False, label="GatewayLoggingHandler")
gateway_logging_handler.style = "#fce4ec"
gateway_logging_handler.fill = "#fce4ec"

request_validator = Node("RequestValidator", show=False, label="RequestValidator")
request_validator.style = "#fce4ec"
request_validator.fill = "#fce4ec"

netty_server_handler = Node("NettyServerHandler", show=False, label="NettyServerHandler")
netty_server_handler.style = "#fce4ec"
netty_server_handler.fill = "#fce4ec"

netty_connection_manage_handler = Node("NettyConnectionManageHandler", show=False, label="NettyConnectionManageHandler")
netty_connection_manage_handler.style = "#fce4ec"
netty_connection_manage_handler.fill = "#fce4ec"

request_processor = Node("RequestProcessor", show=False, label="RequestProcessor")
request_processor.style = "#fce4ec"
request_processor.fill = "#fce4ec"

# Components within Server
spring_config = Node("spring.xml", show=False, label="Spring Configuration")
spring_config.style = "#f3e5f5"
spring_config.fill = "#f3e5f5"

# Connections - Core to Processor
d.add_edge(core, processor, label="utilities for message handling")

# Connections - Processor to Transport
d.add_edge(processor, transport, label="processing logic")

# Connections - Transport to Server
d.add_edge(transport, server, label="network I/O")

# Connections - Server to Core
d.add_edge(server, core, label="configuration")

# Connections within Core
d.add_edge(gateway_config, service_base, label="central config")
d.add_edge(service_base, url_util, label="lifecycle hooks")
d.add_edge(url_util, http_clients, label="URL encoding")
d.add_edge(http_clients, named_thread_factory, label="thread pool")
d.add_edge(named_thread_factory, message_entities, label="thread naming")
d.add_edge(message_entities, response_status, label="payload")
d.add_edge(message_entities, subscription, label="subscription")

# Connections within Processor
d.add_edge(consumer_manager, internal_consumer, label="consumer management")
d.add_edge(internal_consumer, http_message_listener, label="message listening")
d.add_edge(http_message_listener, http_executor, label="HTTP POST")
d.add_edge(producer_manager, produce_message_processor, label="producer management")
d.add_edge(http_executor, producer_manager, label="request processing")

# Connections within Transport
d.add_edge(netty_gateway_server, request_decoder, label="HTTP decode")
d.add_edge(request_decoder, response_encoder, label="response encode")
d.add_edge(netty_gateway_server, gateway_logging_handler, label="logging")
d.add_edge(request_validator, netty_server_handler, label="request validation")
d.add_edge(netty_server_handler, netty_connection_manage_handler, label="channel lifecycle")
d.add_edge(netty_connection_manage_handler, request_processor, label="pipeline")
d.add_edge(request_processor, netty_gateway_server, label="request handling")

# Connections within Server
d.add_edge(spring_config, consumer_manager, label="wire components")
d.add_edge(spring_config, producer_manager, label="wire components")
d.add_edge(spring_config, netty_gateway_server, label="wire components")
d.add_edge(spring_config, http_message_listener, label="wire components")
d.add_edge(spring_config, request_validator, label="wire components")
d.add_edge(spring_config, gateway_logging_handler, label="wire components")
d.add_edge(spring_config, netty_server_handler, label="wire components")
d.add_edge(spring_config, request_processor, label="wire components")
d.add_edge(spring_config, consumer_manager, label="wire components")

# Edge styles for communication
d.add_edge(processor, transport, style="dashed", color="#00bcd4", label="communication")
d.add_edge(transport, server, style="dashed", color="#00bcd4", label="communication")
d.add_edge(server, core, style="dashed", color="#00bcd4", label="communication")

# Annotations for connectivity, static behavior, maintainability
d.add_edge(service_base, subscription, label="observer pattern", style="dotted", color="#ff9800")
d.add_edge(consumer_manager, internal_consumer, label="factory pattern", style="dotted", color="#ff9800")
d.add_edge(http_executor, producer_manager, label="strategy pattern", style="dotted", color="#ff9800")
d.add_edge(netty_gateway_server, request_processor, label="chain of responsibility", style="dotted", color="#ff9800")
d.add_edge(consumer_manager, netty_gateway_server, label="observer pattern", style="dotted", color="#ff9800")
d.add_edge(http_message_listener, netty_gateway_server, label="http request", style="dotted", color="#ff9800")
d.add_edge(request_processor, netty_gateway_server, label="protocol handling", style="dotted", color="#ff9800")

# Layer labels
d.add_node(Edge(core, processor, label="Core", style="invis"))

# Show the diagram
d.render("rocketmq-gateway", view=True, show=False)
print("Diagram generated successfully.")