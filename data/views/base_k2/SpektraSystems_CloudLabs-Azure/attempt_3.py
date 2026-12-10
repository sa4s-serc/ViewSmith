import diagrams.azure.compute as azcompute
import diagrams.azure.database as azdb
import diagrams.azure.identity as azid
import diagrams.azure.integration as azint
import diagrams.azure.migration as azmig
import diagrams.azure.monitor as azmonitor
import diagrams.azure.network as aznet
import diagrams.azure.storage as azstor
import diagrams.azure.web as azweb
import diagrams.k8s.compute as k8s
import diagrams.onprem.monitoring as onpremmon
import diagrams.generic.blank as blank


with diagrams.Diagram("SpectraSystems CloudLabs-Azure - Azure Monitoring Workshop", show=False, direction="LR") as diagram:

    # Workload Layer
    eshoponweb = azweb.AppServices("eShoponWeb (ASP.NET)\non AKS via Dev Spaces")
    aks = azcompute.AKS("AKS\nDeployment")
    sql_server = azdb.SQL("SQL Server\nVM + Scale Set")
    grafana = onpremmon.Grafana("Grafana\non Azure Web App for Containers")
    workbooks = blank.Blank("Azure Monitor Workbooks\nmulti-visualization dashboards", _fontsize=10)

    # Telemetry Layer
    app_insights = azmonitor.Devops("Application Insights\nSDK instrumentation")
    container_insights = azmonitor.Metrics("Container Insights\n(logs/perf)")
    log_analytics = azmonitor.Monitor("Log Analytics\nKQL queries\n(Perf, Heartbeat, app, cross-source joins)")
    monitor_metrics = azmonitor.Metrics("Azure Monitor\nMetrics + Alert Rules")
    action_groups = blank.Blank("Action Groups\nemail alerts\nsuppression rules", _fontsize=10)

    # Response Layer
    alert_rules = blank.Blank("Alert Rules\nARM-template bulk generation\nweekend suppression", _fontsize=10)

    # Connections
    diagram.add_edge(eshoponweb, aks, label="deploy via Dev Spaces (Ctrl+F5)")
    diagram.add_edge(aks, sql_server, label="database traffic")
    diagram.add_edge(sql_server, monitor_metrics, label="metrics")
    diagram.add_edge(eshoponweb, app_insights, label="instrumentation")
    diagram.add_edge(aks, container_insights, label="telemetry")
    diagram.add_edge(eshoponweb, log_analytics, label="logs + KQL")
    diagram.add_edge(eshoponweb, grafana, label="dashboard (Web App for Containers)")
    diagram.add_edge(log_analytics, workbooks, label="visualize")

    # Telemetry -> Response
    diagram.add_edge(app_insights, action_groups, label="exceptions")
    diagram.add_edge(container_insights, action_groups, label="container alerts")
    diagram.add_edge(monitor_metrics, action_groups, label="metric alerts")
    diagram.add_edge(log_analytics, action_groups, label="KQL correlation")
    diagram.add_edge(action_groups, alert_rules, label="rule definitions")

    diagram.save("azure-monitoring-workshop.png")