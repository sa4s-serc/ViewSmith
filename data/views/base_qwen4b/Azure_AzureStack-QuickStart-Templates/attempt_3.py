from diagrams.aws.general import Client
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.compute import VM, VMSS, AvailabilitySets, Disks
from diagrams.azure.network import VirtualNetworks, Subnets, RouteFilters, NetworkSecurityGroupsClassic, PublicIpAddresses
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.integration import ServiceBus, EventGridTopics
from diagrams.azure.database import SQLServers
from diagrams.azure.web import AppServices
from diagrams.programming.flowchart import StartEnd, Process
from diagrams.azure.security import KeyVaults
from diagrams.programming.language import PowerShell, Bash

# Define the diagram
diagram = Client()

# Create nodes for components
# Infrastructure & Networking
vnet = VirtualNetworks("Azure Stack Virtual Network", fill_color="#B0C4DE", shape="cloud")
subnet_default = Subnets("Default Subnets", fill_color="#B0C4DE", shape="router")
subnet_ad = Subnets("AD Subnets", fill_color="#B0C4DE", shape="router")
subnet_data = Subnets("Data Subnets", fill_color="#B0C4DE", shape="router")
nsg = NetworkSecurityGroupsClassic("Network Security Groups", fill_color="#B0C4DE", shape="router")
pspn = PublicIpAddresses("Public IPs", fill_color="#B0C4DE", shape="server")
site2site = Client("Site-to-Site VPN", fill_color="#B0C4DE", shape="server")

# Identity & Governance
ad_forest = ActiveDirectory("Active Directory Forest", fill_color="#E6E6E6", shape="server")
keyvault = KeyVaults("Azure Key Vault", fill_color="#0078D7", shape="server")

# Compute & Scalability
vm_linux = VM("Linux VM (Ubuntu/RHEL)", fill_color="#0078D7", shape="server")
vm_windows = VM("Windows VM (Server)", fill_color="#E81123", shape="server")
vm_scale_set = VMSS("VM Scale Set (Auto-scaling)", fill_color="#00A4EF", shape="server")
availability_set = AvailabilitySets("Availability Set (HA)", fill_color="#5F9EA0", shape="server")

# Data & Application Platforms
sql_db = SQLServers("SQL Server Managed Instance", fill_color="#3399CC", shape="database")
storage_acct = StorageAccounts("Storage Accounts (VHD/Images)", fill_color="#0078D7", shape="server")
service_bus = ServiceBus("Service Bus (Messaging)", fill_color="#3399CC", shape="server")
event_grid = EventGridTopics("Event Grid", fill_color="#3399CC", shape="server")
app_service = AppServices("Azure App Service", fill_color="#3399CC", shape="server")

# DevOps & Monitoring
boot_script = Process("Boot Script & DSC (PowerShell)", fill_color="#5F9EA0", shape="command")
monitoring = Client("Monitoring Agent (MMAM)", fill_color="#00A4EF", shape="server")
script_ext = Client("Custom Script Extension", fill_color="#999999", shape="server")

# Start/End Nodes
start_node = StartEnd("Deployment Initiated", fill_color="#0078D7", shape="start")
end_node = StartEnd("Deployment Complete", fill_color="#0078D7", shape="end")

# Create connections
# Start node
start_node >> boot_script
start_node >> vnet

# Boot Script & Golden Image Pattern
boot_script >> vm_linux
boot_script >> vm_windows

# VNet & Hybrid Connectivity
vnet >> site2site
site2site >> vm_windows
vnet >> subnet_default
site2site >> subnet_default

# Subnets & Resources
subnet_default >> vm_linux
subnet_default >> vm_scale_set
subnet_default >> vm_windows

subnet_ad >> ad_forest
subnet_data >> sql_db
subnet_data >> storage_acct

# Security
nsg >> subnet_default
nsg >> subnet_ad
nsg >> subnet_data

# Identity Integration
ad_forest >> keyvault
keyvault >> vm_windows
keyvault >> vm_linux

# Compute Patterns
vm_scale_set >> service_bus
vm_scale_set >> monitoring

availability_set >> sql_db

# App Platforms
vm_windows >> app_service
app_service >> event_grid

# Storage & Image Management
storage_acct >> vm_linux
storage_acct >> boot_script

# Monitoring & Feedback
monitoring >> ad_forest
monitoring >> vm_scale_set
sql_db >> monitoring

# High-level flow
start_node >> vnet
vnet >> end_node

# Add annotations for architectural patterns
diagram.add_note("Modular Composition: Nested Templates", fill_color="lightgrey")
diagram.add_note("Extension Driven: Script Extensions for OS Config", fill_color="lightgrey")
diagram.add_note("Hybrid Connectivity: Site-to-Site VPN", fill_color="lightgrey")
diagram.add_note("Secure Secrets: Azure Key Vault Integration", fill_color="lightgrey")
diagram.add_note("Golden Image: Pre-provisioned VMs", fill_color="lightgrey")
diagram.add_note("Scalability: VM Scale Sets", fill_color="lightgrey")

# Finalize diagram
diagram.show(filename="azure_stack_architecture")