```python
from diagrams.azure.general import Azure
from diagrams.azure.network import VirtualNetworks, Subnets, PrivateSubnet, PublicSubnet, VNet, OnPremisesNetwork
from diagrams.azure.compute import VM, VMSS, AppServices, KubernetesServices, FunctionApps, VMWindows, VMLinux
from diagrams.azure.storage import StorageAccounts, BlobStorage, QueueStorage, TableStorage
from diagrams.azure.database import SQL, SQLManagedInstances, CosmosDb, SQLDatabases, SQLDatawarehouse
from diagrams.azure.web import AppServices as APS, CDNProfiles, FrontDoors, DNSZones
from diagrams.azure.iot import IoTHub, DeviceProvisioningServices
from diagrams.azure.integration import LogicApps, EventGridTopics, ServiceBus, EventHubClusters, LogicAppsCustomConnector
from diagrams.azure.monitor import ApplicationInsights, Logs, Metrics, ChangeAnalysis, Monitor
from diagrams.azure.migration import DatabaseMigrationServices, DataBox, DataBoxEdge
from diagrams.azure.identity import ActiveDirectory, ConditionalAccess, ManagedIdentities, AccessReview
from diagrams.azure.security import KeyVaults, Firewall, Sentinel, Defender
from diagrams.azure.general import Managementgroups, Subscriptions, Resourcegroups

# Define the main components
main_azure = Azure("SpektraSystems_CloudLabs-Azure", label="CloudLabs-Azure", shape="container")

# Infrastructure Clusters
governance_cluster = Cluster("1. Governance & Security")
migration_cluster = Cluster("2. Workload Migration")
data_ml_cluster = Cluster("3. Data Engineering & ML")
app_dev_cluster = Cluster("4. Application Development & Modernization")
observability_cluster = Cluster("5. Observability & Monitoring")

# Core Infrastructure - Networking
vnet = VirtualNetworks("VNet-Central", "VNet-App", "VNet-DB", key="azure")
central_subnet = Subnets("Central-Subnet", "Public-Subnet", "Private-Subnet", key="azure")
app_subnet = PublicSubnet("App-Subnet", "App-Subnet-DNS", key="azure")
db_subnet = PrivateSubnet("DB-Subnet", "DB-Subnet-Private", key="azure")
dns_zone = DNSZones("Azure DNS Zone", key="azure")
cdn_profile = CDNProfiles("CDN-Profile", key="azure")
front_door = FrontDoors("Front Door", key="azure")

# Core Infrastructure - Compute & Compute Patterns
vm_cluster = VMSS("VM-Cluster", key="azure")
vm_app = VMLinux("App-VM", key="azure")
vm_db = VMWindows("DB-VM", key="azure")
aks_cluster = KubernetesServices("AKS-Cluster", key="azure")
fn_app = FunctionApps("FunctionApp", key="azure")
app_service_plan = AppServices("AppService-Plan", key="azure")
app_service = AppServices("eShopOnWeb-App", key="azure")
bots = IoTHub("BotService", key="azure")
onprem_network = OnPremisesNetwork("On-Premise Network", key="azure")
onprem_vm = VM("On-Premise VM", key="azure")
onprem_db = SQL("On-Premise SQL", key="azure")

# Core Infrastructure - Storage & Data
blob_storage = StorageAccounts("BlobStorage", key="azure", shape="disk")
queue_storage = QueueStorage("QueueStorage", key="azure", shape="disk")
table_storage = TableStorage("TableStorage", key="azure", shape="disk")
sql_cluster = SQLManagedInstances("SQL-Managed", key="azure")
sql_server = SQL("SQL-Server", key="azure", shape="database")
cosmos_db = CosmosDb("CosmosDB", key="azure", shape="database")
synapse_analytics = SQLDatawarehouse("Synapse-Analytics", key="azure", shape="database")
event_hubs = EventHubClusters("EventHubs", key="azure", shape="queue")

# Core Infrastructure - Observability
app_insights = ApplicationInsights("App Insights", key="azure", shape="monitoring")
log_analytics = Logs("Log Analytics", key="azure", shape="monitoring")
metrics = Metrics("Azure Monitor Metrics", key="azure", shape="monitoring")
grafana = ApplicationInsights("Grafana", key="azure", shape="monitoring")
workbook = ApplicationInsights("Microsoft Workbooks", key="azure", shape="monitoring")

# Core Infrastructure - Migration
databox = DataBox("DataBox", key="azure", shape="disk")
dbms = DatabaseMigrationServices("DatabaseMigrationService", key="azure", shape="database")

# Core Infrastructure - Identity & Security
ad = ActiveDirectory("Azure AD", key="azure", shape="identity")
conditional_access = ConditionalAccess("Conditional Access", key="azure", shape="security")
key_vault = KeyVaults("KeyVaults", key="azure", shape="security")
sentinel = Sentinel("Azure Sentinel", key="azure", shape="security")
defender = Defender("Defender", key="azure", shape="security")
managed_identities = ManagedIdentities("Managed Identities", key="azure", shape="identity")

# Connectors (Edges)

# Governance Layer
mg_node = Node("Management Groups", "AZ-GOV")
mg_node.connect(governance_cluster)
ad_node = Node("Active Directory", "AZ-GOV")
ad_node.connect(governance_cluster)
ad.connect(mg_node)
key_vault_node = Node("KeyVaults", "AZ-GOV")
key_vault_node.connect(governance_cluster)
ad.connect(key_vault_node)
conditional_access_node = Node("Conditional Access", "AZ-GOV")
conditional_access_node.connect(governance_cluster)
conditional_access_node.connect(ad_node)
conditional_access_node.connect(key_vault_node)

# Networking Layer
vnet_node = Node("Virtual Network", "CORNER")
vnet_node.connect(governance_cluster)
vnet_node.connect(app_dev_cluster)
vnet_node.connect(data_ml_cluster)
vnet_node.connect(observability_cluster)
onprem_network.connect(vnet_node)
vnet.connect(vnet_node)

# Compute Layer
vm_node = Node("Virtual Machines", "CORNER")
vm_node.connect(vnet_node)
vm_node.connect(observability_cluster)
vm_app.connect(vnet_node)
vm_db.connect(vnet_node)
vm_cluster.connect(vnet_node)
aks_cluster.connect(vnet_node)
fn_app.connect(vnet_node)
app_service.connect(vnet_node)
bots.connect(vnet_node)
onprem_vm.connect(dbms)

# Storage & Data Layer
blob_node = Node("Blob Storage", "CORNER")
blob_node.connect(vnet_node)
blob_node.connect(app_dev_cluster)
blob_node.connect(data_ml_cluster)
queue_node = Node("Queue Storage", "CORNER")
queue_node.connect(vnet_node)
queue_node.connect(app_dev_cluster)
table_node = Node("Table Storage", "CORNER")
table_node.connect(vnet_node)
sql_cluster_node = Node("SQL Managed", "CORNER")
sql_cluster_node.connect(vnet_node)
sql_cluster_node.connect(onprem_db) # Migration path
cosmos_node = Node("Cosmos DB", "CORNER")
cosmos_node.connect(vnet_node)
cosmos_node.connect(app_dev_cluster)
cosmos_node.connect(bots)
event_hub_node = Node("Event Hubs", "CORNER")
event_hub_node.connect(vnet_node)
event_hub_node.connect(data_ml_cluster)
synapse_node = Node("Synapse Analytics", "CORNER")
synapse_node.connect(vnet_node)

# Observability Layer
vm_node.connect(app_insights)
vm_app.connect(app_insights)
vm_db.connect(app_insights)
sql_cluster_node.connect(app_insights)
sql_server.connect(app_insights)
app_service.connect(app_insights)
bots.connect(app_insights)
cosmos_node.connect(app_insights)
event_hubs.connect(app_insights)
log_analytics_node = Node("Log Analytics", "OBSERVABILITY")
log_analytics_node.connect(observability_cluster)
metrics_node = Node("Azure Monitor Metrics", "OBSERVABILITY")
metrics_node.connect(observability_cluster)
log_analytics_node.connect(log_analytics)
metrics_node.connect(log_analytics)
kql_node = Node("Kusto Query (KQL)", "OBSERVABILITY")
kql_node.connect(log_analytics_node)
kql_node.connect(metrics_node)
grafana_node = Node("Grafana Dashboard", "OBSERVABILITY")
grafana_node.connect(kql_node)
grafana_node.connect(app_insights)
workbook_node = Node("Microsoft Workbooks", "OBSERVABILITY")
workbook_node.connect(kql_node)

# Migration Layer
migration_tool_node = Node("DataBox", "MIGRATION")
migration_tool_node.connect(vnet_node)
dbms_node = Node("Database Migration Service", "MIGRATION")
dbms_node.connect(migration_tool_node)
dbms_node.connect(onprem_db)
dbms_node.connect(sql_cluster_node)

# Application Development Layer
app_service_plan_node = Node("App Service Plan", "APP-DEV")
app_service_plan_node.connect(app_dev_cluster)
app_service_plan_node.connect(vnet_node)
app_service_plan_node.connect(app_service)
app_service_plan_node.connect(bots)
app_service_plan_node.connect(app_insights)
app_service_plan_node.connect(log_analytics_node)
app_service_plan_node.connect(cdn_profile)
app_service_plan_node.connect(front_door)
fn_app.connect(app_service_plan_node)
app_service.connect(fn_app) # eShop pattern

# Migration Flow
onprem_db.connect(dbms_node)
dbms_node.connect(sql_cluster_node)

# Bot Integration
bots.connect(app_service)
bots.connect(cosmos_node)
bots.connect(app_insights)

# IoT Hub & Event Driven
iot_hub_node = Node("IoT Hub", "OBSERVABILITY")
iot_hub_node.connect(app_dev_cluster)
iot_hub_node.connect(bots)
iot_hub_node.connect(app_insights)
logic_app_node = Node("Logic App", "OBSERVABILITY")
logic_app_node.connect(app_dev_cluster)
logic_app_node.connect(event_hub_node)
logic_app_node.connect(app_insights)
event_grid_node = Node("Event Grid", "OBSERVABILITY")
event_grid_node.connect(app_dev_cluster)
event_grid_node.connect(logic_app_node)
event_grid_node.connect(service_bus)
service_bus_node = Node("Service Bus", "OBSERVABILITY")
service_bus_node.connect(app_dev_cluster)
service_bus_node.connect(event_grid_node)

# Managed Identities & Security
managed_identities_node = Node("Managed Identities", "SECURITY")
managed_identities_node.connect(app_service)
managed_identities_node.connect(iot_hub_node)
managed_identities_node.connect(bots)
managed_identities_node.connect(key_vault_node)
sentinel_node = Node("Azure Sentinel", "SECURITY")
sentinel_node.connect(app_insights)
sentinel_node.connect(log_analytics_node)
defender_node = Node("Defender", "SECURITY")
defender_node.connect(sentinel_node)
key_vault_node.connect(app_service)
key_vault_node.connect(bots)

# Draw the graph
graph = Graph()

# Governance
mg_node = Node("Management Groups", "AZ-GOV")
ad_node = Node("Active Directory", "AZ-GOV")
key_vault_node = Node("KeyVaults", "AZ-GOV")
conditional_access_node = Node("Conditional Access", "AZ-GOV")
mg_node.connect(governance_cluster)
ad_node.connect(governance_cluster)
ad_node.connect(mg_node)
key_vault_node.connect(governance_cluster)
ad_node.connect(key_vault_node)
conditional_access_node.connect(governance_cluster)
conditional_access_node.connect(ad_node)
conditional_access_node.connect(key_vault_node)

# Networking
vnet_node = Node("Virtual Network", "CORNER")
vnet_node.connect(governance_cluster)
vnet_node.connect(app_dev_cluster)
vnet_node.connect(data_ml_cluster)
vnet_node.connect(observability_cluster)

# Compute
vm_node = Node("Virtual Machines", "CORNER")
vm_node.connect(vnet_node)
vm_node.connect(observability_cluster)
vm_app.connect(vnet_node)
vm_db.connect(vnet_node)
vm_cluster.connect(vnet_node)
aks_cluster.connect(vnet_node)
fn_app.connect(vnet_node)
app_service_plan_node.connect(vnet_node)
app_service.connect(vnet_node)
bots.connect(vnet_node)
onprem_vm.connect(dbms_node)

# Storage & Data
blob_node = Node("Blob Storage", "CORNER")
blob_node.connect(vnet_node)
blob_node.connect(app_dev_cluster)
blob_node.connect(data_ml_cluster)
queue_node = Node("Queue Storage", "CORNER")
queue_node.connect(vnet_node)
queue_node.connect(app_dev_cluster)
table_node = Node("Table Storage", "CORNER")
table_node.connect(vnet_node)
sql_cluster_node = Node("SQL Managed", "CORNER")
sql_cluster_node.connect(vnet_node)
sql_cluster_node.connect(onprem_db)
cosmos_node = Node("Cosmos DB", "CORNER")
cosmos_node.connect(vnet_node)
cosmos_node.connect(app_dev_cluster)
cosmos_node.connect(bots)
event_hub_node = Node("Event Hubs", "CORNER")
event_hub_node.connect(vnet_node)
event_hub_node.connect(data_ml_cluster)
synapse_node = Node("Synapse Analytics", "CORNER")
synapse_node.connect(vnet_node)

# Observability
vm_node.connect(app_insights)
vm_app.connect(app_insights)
vm_db.connect(app_insights)
sql_cluster_node.connect(app_insights)
sql_server.connect(app_insights)
app_service_plan_node.connect(app_insights)
app_service.connect(app_insights)
bots.connect(app_insights)
cosmos_node.connect(app_insights)
event_hubs.connect(app_insights)
log_analytics_node = Node("Log Analytics", "OBSERVABILITY")
log_analytics_node.connect(observability_cluster)
metrics_node = Node("Azure Monitor Metrics", "OBSERVABILITY")
metrics_node.connect(observability_cluster)
log_analytics_node.connect(log_analytics)
metrics_node.connect(log_analytics)
kql_node = Node("Kusto Query (KQL)", "OBSERVABILITY")
kql_node.connect(log_analytics_node)
kql_node.connect(metrics_node)
grafana_node = Node("Grafana Dashboard", "OBSERVABILITY")
grafana_node.connect(kql_node)
grafana_node.connect(app_insights)
workbook_node = Node("Microsoft Workbooks", "OBSERVABILITY")
workbook_node.connect(kql_node)

# Migration
migration_tool_node = Node("DataBox", "MIGRATION")
migration_tool_node.connect(vnet_node)
dbms_node = Node("Database Migration Service", "MIGRATION")
dbms_node.connect(migration_tool_node)
dbms_node.connect(onprem_db)
dbms_node.connect(sql_cluster_node)

# Application Dev
app_service_plan_node.connect(app_dev_cluster)
app_service_plan_node.connect(app_service)
app_service_plan_node.connect(bots)
app_service_plan_node.connect(cdn_profile)
app_service_plan_node.connect(front_door)
fn_app.connect(app_service_plan_node)
app_service.connect(fn_app)

# IoT & Events
iot_hub_node = Node("IoT Hub", "OBSERVABILITY")
iot_hub_node.connect(app_dev_cluster)
iot_hub_node.connect(bots)
iot_hub_node.connect(app_insights)
logic_app_node = Node("Logic App", "OBSERVABILITY")
logic_app_node.connect(app_dev_cluster)
logic_app_node.connect(event_hub_node)
logic_app_node.connect(app_insights)
event_grid_node = Node("Event Grid", "OBSERVABILITY")
event_grid_node.connect(app_dev_cluster)
event_grid_node.connect(logic_app_node)
service_bus_node = Node("Service Bus", "OBSERVABILITY")
service_bus_node.connect(app_dev_cluster)
service_bus_node.connect(event_grid_node)

# Security
managed_identities_node = Node("Managed Identities", "SECURITY")
managed_identities_node.connect(app_service)
managed_identities_node.connect(iot_hub_node)
managed_identities_node.connect(bots)
managed_identities_node.connect(key_vault_node)
sentinel_node = Node("Azure Sentinel", "SECURITY")
sentinel_node.connect(app_insights)
sentinel_node.connect(log_analytics_node)
defender_node = Node("Defender", "SECURITY")
defender_node.connect(sentinel_node)
key_vault_node.connect(app_service)
key_vault_node.connect(bots)

# Draw Graph
graph = Graph()

# Governance
mg_node = Node("Management Groups", "AZ-GOV")
ad_node = Node("Active Directory", "AZ-GOV")
key_vault_node = Node("KeyVaults", "AZ-GOV")
conditional_access_node = Node("Conditional Access", "AZ-GOV")
mg_node.connect(governance_cluster)
ad_node.connect(governance_cluster)
ad_node.connect(mg_node)
key_vault_node.connect(governance_cluster)
ad_node.connect(key_vault_node)
conditional_access_node.connect(governance_cluster)
conditional_access_node.connect(ad_node)
conditional_access_node.connect(key_vault_node)

# Networking
vnet_node = Node("Virtual Network", "CORNER")
vnet_node.connect(governance_cluster)
vnet_node.connect(app_dev_cluster)
vnet_node.connect(data_ml_cluster)
vnet_node.connect(observability_cluster)

# Compute
vm_node = Node("Virtual Machines", "CORNER")
vm_node.connect(vnet_node)
vm_node.connect(observability_cluster)
vm_app.connect(vnet_node)
vm_db.connect(vnet_node)
vm_cluster.connect(vnet_node)
aks_cluster.connect(vnet_node)
fn_app.connect(vnet_node)
app_service_plan_node.connect(vnet_node)
app_service.connect(vnet_node)
bots.connect(vnet_node)
onprem_vm.connect(dbms_node)

# Storage & Data
blob_node = Node("Blob Storage", "CORNER")
blob_node.connect(vnet_node)
blob_node.connect(app_dev_cluster)
blob_node.connect(data_ml_cluster)
queue_node = Node("Queue Storage", "CORNER")
queue_node.connect(vnet_node)
queue_node.connect(app_dev_cluster)
table_node = Node("Table Storage", "CORNER")
table_node.connect(vnet_node)
sql_cluster_node = Node("SQL