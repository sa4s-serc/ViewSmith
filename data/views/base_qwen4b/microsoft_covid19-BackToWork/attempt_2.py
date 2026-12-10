from diagrams import CL
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import InputOutput
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Output
from diagrams.azure.web import Teams
from diagrams.saas.chat import Teams as TeamsChat
from diagrams.saas.chat import Slack
from diagrams.onprem.analytics import PowerBI
from diagrams.azure.compute import FunctionApps
from diagrams.azure.web import AppServiceCertificates
from diagrams.onprem.database import MSSQL
from diagrams.saas.cdn import Cloudflare
from diagrams.saas.logging import DataDog

# Define nodes
user = CL(StartEnd, "Employee User")
bot = CL(Teams, "Microsoft Healthcare Bot")
bot_interface = CL(TeamsChat, "Teams Chat Interface")
bot_slack = CL(Slack, "Slack Interface")
cdn = CL(Cloudflare, "CDN")
functions = CL(FunctionApps, "Azure Functions (.NET Core v3)")
db = CL(MSSQL, "Azure SQL Database")
auth = CL(AppServiceCertificates, "Azure AD / JWT Auth")
notification_service = CL(DataDog, "Notification Engine (SendGrid/Twilio)")
power_bi = CL(PowerBI, "Power BI Analytics")
fhir_adapter = CL(Process, "FHIR Adapter")
db_helper = CL(Process, "DbHelper (Generic Repository)")
notification_helper = CL(Process, "NotificationHelper")

# Create graph
g = CL(ratio=1.5)

# Layer 1: Client/Interface
g += bot
g += bot_interface
g += bot_slack
g += user

# Layer 2: Infrastructure/CDN
g += cdn

# Layer 3: Compute/API Gateway
g += functions
g += auth

# Layer 4: Data Layer
g += db

# Layer 5: Internal Services & Helpers (Abstracted)
g += notification_service
g += db_helper
g += notification_helper
g += fhir_adapter
g += power_bi

# Connections: Client -> CDNs -> Bot/Interfaces
g += arrow(user, cdn, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(cdn, bot, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(cdn, bot_interface, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(cdn, bot_slack, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Bot -> Functions (REST API)
g += arrow(bot, functions, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(bot_interface, functions, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(bot_slack, functions, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Functions -> Auth (Security)
g += arrow(functions, auth, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Functions -> Helpers (Internal Logic)
g += arrow(functions, db_helper, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(functions, notification_helper, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(functions, fhir_adapter, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Functions -> Database (Primary Read/Write)
g += arrow(functions, db, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Helpers -> Database (Specific Operations)
g += arrow(db_helper, db, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(fhir_adapter, db, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Functions -> Notifications (Async)
g += arrow(functions, notification_service, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(functions, notification_helper, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Notifications -> External Channels (Email, SMS, Teams)
g += arrow(notification_service, bot_interface, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(notification_service, bot_slack, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(notification_service, user, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Functions -> Analytics
g += arrow(functions, power_bi, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Helper: Programmatic Trigger (JWT Generation)
g += arrow(functions, fhir_adapter, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(fhir_adapter, power_bi, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")

# Helper: Request Status Flow (Decision)
g += arrow(functions, Decision, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")
g += arrow(Decision, Output, style="fill:#333;stroke:#333;stroke-width:2px;direction=right")