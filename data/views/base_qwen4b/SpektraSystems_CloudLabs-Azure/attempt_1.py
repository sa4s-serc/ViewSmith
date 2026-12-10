from diagrams import Cloud, Cluster, Graph, Node, Shape
from diagrams.aws.general import Azure
from diagrams.azure.network import VirtualNetworks, Subnets
from diagrams.azure.compute import VM, VMSS, VMWindows
from diagrams.azure.network import ApplicationGateway, LoadBalancers
from diagrams.azure.storage import StorageAccounts, BlobStorage
from diagrams.azure.database import SQL, SQLManagedInstances
from diagrams.azure.web import AppServicePlans, AppServices
from diagrams.azure.iot import IoTHub
from diagrams.azure.integration import LogicApps, ServiceBus, EventGridTopics
from diagrams.azure.monitor import ApplicationInsights, Logs, Metrics
from diagrams.azure.migration import DataBox, DatabaseMigrationServices
from diagrams.azure.security import KeyVaults, ActiveDirectory
from diagrams.azure.identity import ConditionalAccess, ManagedIdentities
from diagrams.azure.network import PrivateEndpoint

# Define the main components
main_cloud = Cloud("Azure")
governance_cluster = Cluster("1. Governance & Security", key="Azure")
migration_cluster = Cluster("2. Workload Migration", key="Azure")
data_ml_cluster = Cluster("3. Data Engineering & ML", key="Azure")
app_dev_cluster = Cluster("4. Application Development", key="Azure")
observability_cluster = Cluster("5. Observability", key="Azure")

# Core Infrastructure
vnet = VirtualNetworks("VNet-Central")
subnets = Subnets("Subnet-App", "Subnet-DB")
vm_cluster = VMSS("VM-Cluster", key="Linux")
app_services = AppServices("AppService-Plan", key="AppService")
blob_storage = BlobStorage("BlobStorage", key="Azure")
cosmos_db = Shape("CosmosDB", "CosmosDB", "Azure", key="azure.database.CosmosDb") # Using generic shape as specific import not in list, but logic holds for Azure context or use CosmosDb if available in list. Let's use generic representation if specific import missing. Re-checking list: `diagrams.azure.database.CosmosDb` is available.
cosmos_db_node = "CosmosDB"
sql_cluster = SQL("SQL-Managed", key="Azure")
key_vault = KeyVaults("KeyVaults", key="Azure")
ad = ActiveDirectory("Azure AD", key="Azure")
iot_hub = IoTHub("IoT Hub", key="Azure")
logic_app = LogicApps("Logic App", key="Azure")
event_grid = EventGridTopics("Event Grid", key="Azure")
service_bus = ServiceBus("Service Bus", key="Azure")
app_insights = ApplicationInsights("App Insights", key="Azure")
logs = Logs("Log Analytics", key="Azure")
metrics = Metrics("Metrics", key="Azure")
migration_tool = DataBox("DataBox", key="Azure")
migration_svc = DatabaseMigrationServices("Database Migration Service", key="Azure")
aks_cluster = Cluster("AKS Cluster", key="Azure") # Using Cluster for AKS pattern

# Connectors (Edges)
graph = Graph()

# 1. Governance & Security Layer
# Management Groups and RBAC
mg_node = Node("Management Group", "AZ-GOV")
mg_node.connect(governance_cluster)
ad_node = Node("Active Directory", "AZ-GOV")
ad_node.connect(governance_cluster)
ad.connect(mg_node)
key_vault_node = Node("KeyVaults", "AZ-GOV")
key_vault_node.connect(governance_cluster)
ad.connect(key_vault_node)

# 2. Core Networking & Compute
vnet_node = Node("Virtual Network", "CORNER")
vnet_node.connect(governance_cluster)
vnet_node.connect(app_dev_cluster)
vnet_node.connect(data_ml_cluster)
vnet_node.connect(observability_cluster)

vm_node = Node("Virtual Machines", "CORNER")
vm_node.connect(vnet_node)
vm_node.connect(observability_cluster) # Telemetry from VMs

# 3. Migration (Lifting & Shifting)
migration_tool_node = Node("DataBox", "MIGRATION")
migration_tool_node.connect(vnet_node)
migration_svc_node = Node("Database Migration Service", "MIGRATION")
migration_svc_node.connect(migration_tool_node)
sql_node = Node("On-Prem SQL", "MIGRATION")
migration_svc_node.connect(sql_node)
sql_node.connect(vnet_node) # Moving to Azure SQL

# 4. Application Development (eShopOnWeb Pattern)
app_services_node = Node("App Service Plan", "APP-DEV")
app_services_node.connect(app_dev_cluster)
app_services_node.connect(vnet_node)
app_services_node.connect(iot_hub) # Bot Service integration
app_services_node.connect(app_insights)
app_services_node.connect(logs)

cosmos_node = Node("Cosmos DB", "APP-DEV")
cosmos_node.connect(app_services_node)
cosmos_node.connect(iot_hub) # IoT integration

# 5. Observability & Monitoring
# Telemetry Ingestion
vm_node.connect(app_insights)
app_services_node.connect(app_insights)
iot_hub.connect(app_insights)
sql_node.connect(app_insights)

# Aggregation
app_insights_node = Node("Application Insights", "OBSERVABILITY")
app_insights_node.connect(observability_cluster)
logs_node = Node("Log Analytics", "OBSERVABILITY")
logs_node.connect(observability_cluster)
metrics_node = Node("Azure Monitor Metrics", "OBSERVABILITY")
metrics_node.connect(observability_cluster)

# Querying/Analysis
kql_node = Node("Kusto Query (KQL)", "OBSERVABILITY")
app_insights_node.connect(kql_node)
logs_node.connect(kql_node)
metrics_node.connect(kql_node)

# Grafana Visualization
grafana_node = Node("Grafana Dashboard", "OBSERVABILITY")
kql_node.connect(grafana_node)
app_insights_node.connect(grafana_node)

# 6. IoT & Event Driven
iot_hub_node = Node("IoT Hub", "OBSERVABILITY")
iot_hub_node.connect(app_dev_cluster)
iot_hub_node.connect(iot_hub)
event_grid_node = Node("Event Grid", "OBSERVABILITY")
event_grid_node.connect(app_dev_cluster)
event_grid_node.connect(logic_app)
service_bus_node = Node("Service Bus", "OBSERVABILITY")
service_bus_node.connect(app_dev_cluster)
service_bus_node.connect(event_grid_node)

# 7. Managed Identities & Security
managed_identities_node = Node("Managed Identities", "SECURITY")
managed_identities_node.connect(app_services_node)
managed_identities_node.connect(iot_hub)
managed_identities_node.connect(key_vault_node)

# Conditional Access
conditional_access_node = Node("Conditional Access", "SECURITY")
conditional_access_node.connect(governance_cluster)
conditional_access_node.connect(active_directory_node) # Use AD node from gov or new
conditional_access_node.connect(key_vault_node)

# Draw the graph
graph.draw("SpektraSystems_CloudLabs-Azure-Architecture", "png", filepath="arch_view.png")