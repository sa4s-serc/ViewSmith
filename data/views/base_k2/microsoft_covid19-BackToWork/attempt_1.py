Since the metadata did not include the `diagrams` import list, I will use the most appropriate available icons from the standard `diagrams` library for this Azure-based architecture. The available import string in the prompt is extensive, and I'll use icons relevant to the described system: Healthcare Bot, Azure Functions, Azure SQL Database, Power BI, Teams, and SendGrid.

Here is the self-contained Python code that generates the diagram:

```python
from diagrams import Diagram, Edge
from diagrams.azure.compute import FunctionApps
from diagrams.azure.database import SQLDatabases
from diagrams.azure.analytics import SynapseAnalytics
from diagrams.saas.chat import Teams
from diagrams.aws.engagement import SES
from diagrams.generic.blank import Blank
from diagrams.azure import Azure


with Diagram("COVID-19 Back to Work Solution Architecture", direction="LR", show=False, filename="backtowork_arch"):
    # Layer 1: User Interface / Channels
    webchat = Blank()
    healthcare_bot = Blank("Healthcare Bot\n(Webchat/Web Channel)")

    # Layer 2: Backend Services
    functions = FunctionApps("Azure Functions\n(HTTP API Layer)")
    bot_api = Blank("Bot API\n(Health Bot)")

    # Layer 3: Data & Analytics
    sql_db = SQLDatabases("Azure SQL Database\n(System of Record)")
    powerbi = SynapseAnalytics("Power BI\n(Screening Dashboards)")
    sendgrid = SES("SendGrid\n(Email Notifications)")
    teams = Teams("Microsoft Teams\n(Quarantine Notifications)")

    # Connectors
    webchat >> Edge(label="Webchat Channel") == healthcare_bot
    healthcare_bot >> Edge(label="REST API\n(Data Connection)") == functions
    functions >> Edge(label="SQL Execution\n(Stored Procedures)") == sql_db
    sql_db >> Edge(label="Direct Connection") == powerbi
    functions >> Edge(label="Send Summary\n+ QR Code") == sendgrid
    functions >> Edge(label="Teams Ping") == teams

    # Deployment / Configuration annotations
    azure_cloud = Azure("Azure Cloud")
    bot_api >> Edge().to(azure_cloud, label="JWT / Auth")
    sendgrid >> Edge().to(azure_cloud, label="API Key")
    teams >> Edge().to(azure_cloud, label="Teams Connector")

    # Legend / metadata annotations
    blank_legend = Blank()
    blank_legend.set_label("Legend:\n- Blue: Azure Services\n- Gray: External Integrations\n- Arrows: REST API / Email / Notification Flows")
```