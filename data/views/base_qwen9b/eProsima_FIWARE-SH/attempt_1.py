from diagrams import Cluster, Diagram
from diagrams.onprem.server import Server
from diagrams.onprem.network import Tcp, Http, Mqtt
from diagrams.programming.language import Cpp
from diagrams.programming.language import Python
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.security import Vault
from diagramsaws import EC2
from diagrams.onprem.cloud import AWS
from diagrams.onprem.monitoring import Prometheus
from diagrams.programming.language import Json

with Diagram("eProsima_FIWARE-SH Integration Service Architecture", show=False):
    # External Systems
    fiware_broker = Server("FIWARE Context Broker", folder="External Systems")
    eprosima_is = Server("eProsima Integration Service", folder="External Systems")
    
    # Configuration Layer (Metadata: Configuration and Initialization)
    config_yaml = Json("Configuration (YAML)\n- host/port\n- types-from", folder="Configuration")
    
    # Core Bridge Module (Metadata: SystemHandle)
    bridge_module = Cluster("SystemHandle Module", folder="Core Bridge")
    with bridge_module:
        system_handle = Cpp("SystemHandle\n(IS_REGISTER_SYSTEM)", shape="hexagon")
        ngsi_connector = Cpp("NGSIV2Connector\n(cURLpp, HTTP)", shape="hexagon")
        type_resolver = Cpp("Type Resolver\n(Dynamic Discovery)", shape="hexagon")
        
    # Management Channel (Metadata: Management Channel HTTP/REST)
    management_channel = Cluster("Management Channel (HTTP/REST)", folder="Communication Channels", folder_style="hierarchy")
    with management_channel:
        rest_client = Http("REST Client (cURLpp)\n(GET/POST/PUT/DELETE)")
        broker_api = Http("Broker API\n(/types?, /entities, /subscriptions)")
        
    # Notification Channel (Metadata: Notification Channel TCP/Listener)
    notification_channel = Cluster("Notification Channel (TCP/ASIO)", folder="Communication Channels", folder_style="hierarchy")
    with notification_channel:
        tcp_listener = Tcp("TCP Listener\n(ASIO, Non-blocking)")
        connection_thread = Tcp("Dedicated Thread\nper Connection")
        
    # Data Conversion & Bridges (Metadata: Data Conversion and Bridging)
    data_pipeline = Cluster("Data Conversion Pipeline", folder="Data Processing")
    with data_pipeline:
        publisher = Cpp("Publisher Bridge\n(IS::TopicPublisher -> JSON)")
        subscriber = Cpp("Subscriber Bridge\n(JSON -> xTypes::DynamicData)")
        type_mapping = Json("Type Mapping Strategy\n(FIWARE Primitives <-> xTypes)")
        
    # Asynchronous Networking Layer (Metadata: Asynchronous Networking Layer)
    async_layer = Cluster("Asynchronous Networking Layer (ASIO)", folder="Infrastructure")
    with async_layer:
        asio_runtime = Tcp("ASIO Runtime\n(Event Loop)")
        
    # Monitoring (Metadata: Build System and Dependencies / Testing)
    observability = Cluster("Observability", folder="Operations")
    with observability:
        metrics = Prometheus("Prometheus Metrics")
        logs = Vault("Structured Logs")
        
    # Relationships
    # Configuration Flow
    config_yaml ~~= system_handle
    
    # System Handle Internal Logic
    system_handle ~~~ ngsi_connector
    ngsi_connector ~~~ type_resolver
    type_resolver ~~~ ngsi_connector
    
    # Management Channel Flow
    ngsi_connector ~~~ rest_client
    rest_client ~~~ broker_api
    ngsi_connector ~~~ fiware_broker
    
    # Notification Channel Flow
    tcp_listener ~~~ connection_thread
    tcp_listener ~~~ asio_runtime
    connection_thread ~~~ ngsi_connector
    tcp_listener ~~~ fiware_broker
    
    # Data Conversion Flow
    subscriber ~~~ type_mapping
    publisher ~~~ type_mapping
    subscriber ~~~ eprosima_is
    publisher ~~~ eprosima_is
    
    # Callbacks (Observer Pattern)
    ngsi_connector ~~~ subscriber
    ngsi_connector ~~~ publisher
    
    # Infrastructure
    asio_runtime ~~~ tcp_listener
    metrics ~~~ ngsi_connector
    logs ~~~ system_handle

with Diagram("Component Breakdown: Data Flow", show=False, direction="LR"):
    # Inbound Flow
    inbound_json = Json("Raw JSON Notification", folder="Inbound")
    parser = Cpp("JSON Parser\n(Flatten Nested Attributes)", folder="Processing")
    xtypes_struct = Json("xTypes::DynamicData", folder="Output")
    
    # Outbound Flow
    xtypes_struct2 = Json("xTypes::DynamicData", folder="Input")
    json_gen = Cpp("JSON Generator\n(Nested Structure)", folder="Processing")
    rest_req = Json("REST Request (JSON)", folder="Outbound")
    
    inbound_json ~~~ parser
    parser ~~~ xtypes_struct
    xtypes_struct ~~~ parser
    parser ~~~ rest_req
    rest_req ~~~ json_gen
    json_gen ~~~ xtypes_struct2
    xtypes_struct2 ~~~ json_gen

with Diagram("Dynamic Type Resolution Lifecycle", show=False):
    discovery = Cpp("Discovery\n(GET /types?)", folder="Runtime")
    registry = Json("Type Registry\n(Map Types to xTypes)", folder="Runtime")
    conversion = Cpp("Conversion\n(Strategy Pattern)", folder="Runtime")
    
    discovery ~~~ registry
    registry ~~~ conversion
    conversion ~~~ discovery