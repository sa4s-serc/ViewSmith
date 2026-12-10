import diagrams
from diagrams import Cloud, Box
from diagrams.programming.language import Cpp
from diagrams.programming.framework import Asyncio
from diagrams.programming.framework import Http
from diagrams.onprem.network import Tcp
from diagrams.onprem.container import Container
from diagrams.programming.framework import Observer
from diagrams.programming.framework import Factory
from diagrams.programming.framework import Command
from diagrams.programming.framework import ControlFlow

# Define the main components
fiware_broker = Box("FIWARE Context Broker", fill="#ffe6cc", stroke="#333")
integration_service = Cloud("eProsima Integration Service", cloud_shape="server", fill="#e6f3ff", stroke="#333")
system_handle = Box("SystemHandle (Orchestrator)", fill="#fff2cc", stroke="#333")
ngsiv2_connector = Box("NGSIV2Connector", fill="#e6ffe6", stroke="#333")
listener = Box("Listener (Asio)", fill="#fff0f5", stroke="#333")
publisher = Box("Publisher", fill="#ffffcc", stroke="#333")
subscriber = Box("Subscriber", fill="#ccffcc", stroke="#333")
conversion = Box("conversion.hpp", fill="#f0f0f0", stroke="#333")

# Define internal components within boxes
# NGSIV2Connector
curlpp = Box("curlpp (HTTP Client)", fill="#fff", stroke="#333", font_size="12", group=True)
# Listener
async_accept = Box("async_accept", fill="#fff", stroke="#333", font_size="12", group=True)
worker_thread = Box("Worker Thread Pool", fill="#fff", stroke="#333", font_size="12", group=True)
# SystemHandle
yaml_config = Box("YAML Config", fill="#fff", stroke="#333", font_size="12", group=True)
schema_registry = Box("Schema Registry", fill="#fff", stroke="#333", font_size="12", group=True)

# Draw connections
# External to SystemHandle (Orchestration)
fiware_broker >> system_handle
integration_service >> system_handle

# SystemHandle to Connector/Listener (Dependency Injection/Creation)
system_handle >> ngsiv2_connector
system_handle >> listener

# Connector to Publisher/Subscriber (Dependency Injection)
ngsiv2_connector >> publisher
ngsiv2_connector >> subscriber

# Publisher/Subscriber to Conversion
publisher >> conversion
subscriber >> conversion

# Conversion to Connector (Data flow)
conversion >> ngsiv2_connector

# Listener to Worker Thread
listener >> worker_thread

# Styling and connections
ngsiv2_connector.add(curlpp, arrowhead="none", arrowtail="none", width=0.5)
listener.add(async_accept, arrowhead="none", arrowtail="none", width=0.5)
system_handle.add(yaml_config, schema_registry, arrowhead="none", arrowtail="none", width=0.5)

# Add arrows for data flow
# Bidirectional flow between broker and connector
fiware_broker >> ngsiv2_connector
ngsiv2_connector >> fiware_broker

# Flow from Connector to Publisher
ngsiv2_connector >> publisher
# Flow from Publisher to Broker (Eventual consistency)
publisher >> fiware_broker

# Flow from Broker to Connector (Subscriber)
fiware_broker >> ngsiv2_connector
ngsiv2_connector >> subscriber
subscriber >> integration_service

# Style the container for the architecture
architecture = Cloud("eProsima_FIWARE-SH Architecture", cloud_shape="server", fill="white", stroke="#333")
architecture += fiware_broker
architecture += integration_service
architecture += system_handle
architecture += ngsiv2_connector
architecture += listener
architecture += publisher
architecture += subscriber
architecture += conversion
architecture += curlpp
architecture += async_accept
architecture += worker_thread
architecture += yaml_config
architecture += schema_registry

# Add internal arrows to boxes to show internal logic
system_handle.add(Command("Configuration Loading", from=yaml_config), arrowhead="triangle", arrowtail="none")
system_handle.add(Command("Schema Discovery", from=schema_registry), arrowhead="triangle", arrowtail="none")
ngsiv2_connector.add(Command("HTTP Request", from=curlpp), arrowhead="triangle", arrowtail="none")
listener.add(Command("Async Accept", from=async_accept), arrowhead="triangle", arrowtail="none")
publisher.add(Command("JSON Conversion", from=conversion), arrowhead="triangle", arrowtail="none")
subscriber.add(Command("Callback Trigger", from=conversion), arrowhead="triangle", arrowtail="none")

return architecture