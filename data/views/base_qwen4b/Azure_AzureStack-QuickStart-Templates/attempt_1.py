from diagrams.general import Blank
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.compute import VM, VMSS, AvailabilitySets
from diagrams.azure.network import VirtualNetworks, Subnets, RouteFilters, NetworkSecurityGroupsClassic, PublicIpAddresses
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.integration import ServiceBus
from diagrams.azure.database import SQLServers, SQLDatawarehouse, SQLManagedInstances
from diagrams.azure.compute import AppServices, ContainerInstances
from diagrams.azure.iot import DigitalTwins
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.console import Console
from diagrams.programming.flowchart import StartEnd, Process

# Define the diagram
diagram = Blank()

# Create nodes for components
vnet = VirtualNetworks("Azure Stack VNet", "ASDK-Production", fill_color="#C0C0C0", shape="cloud")
subnet = Subnets("Production Subnets", fill_color="#C0C0C0", shape="router")
ad_domain = ActiveDirectory("Active Directory Domain Services", fill_color="#E6E6E6")
vm_linux = VM("Linux VM (Ubuntu/RHEL)", fill_color="#0078D7", shape="server")
vm_windows = VM("Windows VM (Server)", fill_color="#E81123", shape="server")
vm_scale_set = VMSS("VM Scale Set (Auto-scaling)", fill_color="#00A4EF", shape="server")
availability_set = AvailabilitySets("Availability Set (HA)", fill_color="#5F9EA0", shape="server")
sql_db = SQLServers("SQL Server (Managed)", fill_color="#3399CC", shape="database")
sql_data_warehouse = SQLDatawarehouse("SQL Data Warehouse", fill_color="#3399CC", shape="database")
redis_cache = Redis("Redis Cache", fill_color="#74AA9B", shape="server")
container_ing = ContainerInstances("Kubernetes/Docker Swarm Cluster", fill_color="#009688", shape="server")
service_bus = ServiceBus("Service Bus (Messaging)", fill_color="#3399CC", shape="server")
iot_hub = DigitalTwins("IoT Hub (Digital Twins)", fill_color="#00A4EF", shape="server")
admin_console = Console("Admin Console (ARM Portal)", fill_color="#FFFFFF", shape="console")

# Create connections
# Start node
start_node = StartEnd("Deployment", fill_color="#0078D7", shape="start")
end_node = EndEnd("Deployment Complete", fill_color="#0078D7", shape="end")

# High-level flow
start_node >> admin_console

# Infrastructure Layer
admin_console >> vnet
vnet >> subnet

# Networking Layer
subnet >> PublicIpAddresses("Public IPs")
subnet >> NetworkSecurityGroupsClassic("NSGs")
subnet >> RouteFilters("Route Tables")

# Compute Layer
subnet >> vm_linux
subnet >> vm_windows
subnet >> vm_scale_set
subnet >> availability_set

# Database Layer
vnet >> sql_db
vnet >> sql_data_warehouse

# Cache Layer
vnet >> redis_cache

# Application Platforms
vnet >> service_bus
vnet >> container_ing
vnet >> iot_hub

# Feedback/Status
sql_db >> admin_console
container_ing >> admin_console

# Add annotations for architectural patterns
diagram.add_note("Modular Composition: Nested Templates")
diagram.add_note("Extension Driven: Script Extensions for OS Config")
diagram.add_note("Hybrid Connectivity: Site-to-Site VPN")
diagram.add_note("Secure Secrets: Azure Key Vault Integration")
diagram.add_note("Golden Image: Pre-provisioned VMs")

# Finalize diagram
diagram.show(filename="azure_stack_architecture")