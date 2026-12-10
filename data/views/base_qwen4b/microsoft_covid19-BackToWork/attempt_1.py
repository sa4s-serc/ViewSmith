from diagrams import CL
from diagrams.azure.compute import FunctionApps
from diagrams.azure.web import AppServicePlans
from diagrams.onprem.database import PostgreSQL
from diagrams.azure.web import Teams
from diagrams.azure.web import AppServiceCertificates
from diagrams.saas.chat import Teams as TeamsChat
from diagrams.saas.cdn import Cloudflare
from diagrams.saas.chat import Slack
from diagrams.onprem.analytics import PowerBI
from diagrams.azure.web import AppServiceDomains
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.flowchart import StartEnd

# Define styles for components
style(function_app) = "fill:#47A248;stroke:#2E5C35;stroke-width:2px;align:center;label:"
style(db) = "fill:#0078D4;stroke:#005A9E;stroke-width:2px;align:center;label:"
style(bot) = "fill:#F25022;stroke:#9E2D1F;stroke-width:2px;align:center;label:"
style(bot_teams) = "fill:#0078D4;stroke:#005A9E;stroke-width:2px;align:center;label:"
style(cd) = "fill:#F4C430;stroke:#B8860B;stroke-width:2px;align:center;label:"
style(power_bi) = "fill:#00B6CF;stroke:#008CA8;stroke-width:2px;align:center;label:"
style(team_chat) = "fill:#0078D4;stroke:#005A9E;stroke-width:2px;align:center;label:"

# Create diagram
g = CL(ratio=1.5)

# Layer: Input - Client Interface
g += CL(StartEnd, "User")
g += CL(Teams, "Microsoft Healthcare Bot")
g += CL(TeamsChat, "Teams Chat")
g += CL(Slack, "Slack Interface")
g += CL(Cloudflare, "CDN")

# Layer: Compute/API Gateway - Azure Functions
g += CL(FunctionApps, "Azure Functions (.NET Core v3)")
g += CL(AppServicePlans, "App Service Plan")
g += CL(AppServiceCertificates, "SSL/TLS")

# Layer: Data Layer - Azure SQL Database
g += CL(PostgreSQL, "Azure SQL Database")

# Layer: Third-Party Services
g += CL(RabbitMQ, "Message Queue (RabbitMQ)")
g += CL(PowerBI, "Power BI Analytics")
g += CL(TeamsBot, "Teams Bot Backend")

# Layer: Infrastructure
g += CL(AppServiceDomains, "Domain")

# Connectors and Flow
# User -> Bot
g += CL(Teams, User)
g += CL(TeamsChat, User)
g += CL(Slack, User)

# Bot -> Functions (REST API)
g += arrow(Teams, FunctionApps, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")
g += arrow(TeamsChat, FunctionApps, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")
g += arrow(Slack, FunctionApps, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")

# Functions -> Database
g += arrow(FunctionApps, PostgreSQL, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")
g += arrow(FunctionApps, AppServicePlans, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")

# Functions -> Messaging (Asynchronous notifications)
g += arrow(FunctionApps, RabbitMQ, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")

# Functions -> Teams Bot (Internal updates)
g += arrow(FunctionApps, TeamsBot, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")

# Bot -> Power BI (Analytics data exposure)
g += arrow(Teams, PowerBI, style="fill:#333;stroke:#333;stroke-width:2px;direction=left")

g = g + CL(AppServiceDomains, AppServiceDomains)