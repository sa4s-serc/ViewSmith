# Azure Monitoring Workshop Architecture

```python
from diagrams.azure.compute import AKS
from diagrams.azure.compute import VMScaleSet
from diagrams.azure.monitor import Monitor
from diagrams.azure.monitor import Logs
from diagrams.azure.monitor import Metrics
from diagrams.azure.monitor import ApplicationInsights
from diagrams.azure.web import AppService
from diagrams.azure.migration import RecoveryServicesVaults
from diagrams.azure.database import SQLServer
from diagrams.k8s.compute import Deployment
from diagrams.k8s.network import Service
from diagrams.generic.blank import Blank
from diagrams.onprem.monitoring import Grafana
from diagrams.azure.monitor import Workbooks

graph = Digraph("Azure Monitoring Workshop - eShoponWeb on AKS", direction="LR")

with graph.edgeLabel("6a. Azure Monitor Workbooks - multi-visualization dashboards", graph.edge_style="dashed"):
    pass

# Workload Layer
graph.edgeLabel("Challenge 3: AKS deployment via Dev Spaces", style="dashed"):
    pass

# eShoponWeb on AKS
eshop = Deployment("eShoponWeb", label="eShoponWeb ASP.NET\nChallenge 3: Dev Spaces AKS iteration")
aks = AKS("AKS Kubernetes Cluster")
svc = Service("eShoponWeb Service")
graph.edge(eshop, aks, "deployed to")
graph.edge(aks, svc, "exposes")

# SQL Server on VM/SC
sql_vm = VMScaleSet("SQL Server VM + Scale Set")
sql = SQLServer("SQL Server")
graph.edge(sql_vm, sql, "hosts")

# Monitoring Layer
app_insights = ApplicationInsights("Application Insights")
log_analytics = Logs("Log Analytics Workspace")
metrics = Metrics("Azure Monitor Metrics")
container_insights = Monitor("Container Insights")

# Response Layer
action_groups = Blank("Action Groups\n(email alerts)")
alert_rules = Blank("Alert Rules\n(ARM template bulk generation)")

# Frontends
grafana = Grafana("Grafana on Azure Web App for Containers")
workbooks = Workbooks("Azure Monitor Workbooks")

# Data Flows
graph.edge(eshop, app_insights, "SDK telemetry")
graph.edge(svc, app_insights, "application telemetry")
graph.edge(sql_vm, metrics, "CPU/memory metrics")
graph.edge(aks, container_insights, "Container Insights")
graph.edge(eshop, log_analytics, "KQL queries (Perf, Heartbeat, app)")
graph.edge(container_insights, log_analytics, "cross-source correlation")

# Alerting
graph.edge(metrics, alert_rules, "alert rules")
graph.edge(log_analytics, alert_rules, "KQL-based alerts")
graph.edge(alert_rules, action_groups, "email notifications")

# Dashboards
graph.edge(log_analytics, grafana, "Log Analytics datasource")
graph.edge(container_insights, grafana, "metrics")
graph.edge(log_analytics, workbooks, "multi-visualization")

# Backup
rsv = RecoveryServicesVaults("Recovery Services Vault")
graph.edge(sql_vm, rsv, "backup")

graph.render("azure-monitoring-workshop", format="png")
```