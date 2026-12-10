from diagrams import Cluster, Node
from diagrams.azure.compute import FunctionApps as Azure_Functions
from diagrams.azure.database import SQL as Azure_SQL
from diagrams.onprem.database import MSSQL as OnPrem_MSSQL
from diagrams.programming.framework import NodeJS as NodeJS_Framework
from diagrams.programming.flowchart import Decision, StartEnd, LoopLimit
from diagrams.aws.management import Cloudwatch as AWS_Cloudwatch
from diagrams.gcp.analytics import PowerBI as PowerBI
from diagrams.aws.security import IAM as AWS_IAM
from diagrams.onprem.network import Nginx as Nginx_WebServer
from diagrams.gis.server import Geoserver as Geoserver
from diagrams.onprem.iac import Terraform as Terraform

# Define the diagram title and style
diagram = Cluster("MAAV-1: Microsoft Advanced Assistant - Serverless Architecture", "#f0f8ff")

# Define clusters for logical grouping
bot_layer = Cluster("Bot Core Layer (Azure Functions)", "messages/bot.js")
presentation_layer = Cluster("Presentation & Rendering Layer", "botdisplay.js")
orchestration_layer = Cluster("Orchestration & Entry Point", "messages/index.js")
database_layer = Cluster("Data Layer (Dual Database Model)", "host.json")
security_layer = Cluster("Security & Access Control", "FEEDBACKDB_NAME")
infrastructure_cluster = Cluster("Infrastructure & CI/CD", "Deploy Pipeline")

# Add nodes to clusters
# Bot Core
bot_layer += NodeJS_Framework("bot.js (Core Engine)", fill_color="#e0e0e0", color="#333")
bot_layer += NodeJS_Framework("Dialog Flows (/sayHello, /auth, /interactiveDataEntry, /batchParser)", fill_color="#e0ffe0", color="#006400")
bot_layer += NodeJS_Framework("Sequelize/Tedious (ORM)", fill_color="#e0e0e0", color="#333")
bot_layer += Decision("Guard Clauses (PIN Check, Auth)", fill_color="#fffacd", color="#000", subgraph_label="Validation Logic")

# Presentation Layer
presentation_layer += NodeJS_Framework("botdisplay.js (Rendering Layer)", fill_color="#e0e0e0", color="#333")
presentation_layer += Node("Adaptive Cards Renderer", fill_color="#fff0f5", color="#8b0000")
presentation_layer += Node("Markdown Text Renderer", fill_color="#fff0f5", color="#8b0000")
presentation_layer += Node("Email Parser (Interpreter Pattern)", fill_color="#f0fff0", color="#006400")

# Orchestration Layer
orchestration_layer += NodeJS_Framework("index.js (Entry Point)", fill_color="#e0e0e0", color="#333")
orchestration_layer += Node("Environment Detector (NODE_ENV)", fill_color="#f5f5dc", color="#8b4513")

# Database Layer
database_layer += Azure_SQL("SQL Server - Primary Database (DB_NAME)", fill_color="#1e90ff", color="#fff")
database_layer += OnPrem_MSSQL("FEEDBACKDB_NAME (Auth/PIN)", fill_color="#8b0000", color="#fff")
database_layer += Node("customer_emaildomain Table", fill_color="#e6e6fa", color="#4b0082", subgraph_label="Schema Management")

# Security Layer
security_layer += AWS_IAM("IAM & Permissions", fill_color="#228B22", color="#fff")
security_layer += Node("PIN Validation Service", fill_color="#ffd700", color="#000")

# Infrastructure Cluster
infrastructure_cluster += Azure_Functions("Azure Function App (Production)", fill_color="#0078d7", color="#fff")
infrastructure_cluster += Node("Bot Emulator (Local Dev)", fill_color="#87ceeb", color="#000")
infrastructure_cluster += Terraform("CI/CD Pipeline", fill_color="#4682b4", color="#fff")
infrastructure_cluster += Node("runGulp.cmd", fill_color="#fffacd", color="#000")

# Draw connections with arrows
# Orchestration to Bot Core
orchestration_layer["index.js"] > bot_layer["bot.js"]

# Bot Core to Presentation Layer
bot_layer["bot.js"] > presentation_layer["botdisplay.js"]
presentation_layer["botdisplay.js"] > presentation_layer["Adaptive Cards Renderer"]
presentation_layer["botdisplay.js"] > presentation_layer["Markdown Text Renderer"]

# Bot Core to Database
bot_layer["bot.js"] > database_layer["dbconnection"]
database_layer["dbconnection"] > database_layer["SQL Server - Primary Database (DB_NAME)"]
database_layer["dbconnection"] > database_layer["FEEDBACKDB_NAME (Auth/PIN)"]

# Bot Core to Security
bot_layer["bot.js"] > security_layer["PIN Validation Service"]
security_layer["PIN Validation Service"] > database_layer["FEEDBACKDB_NAME (Auth/PIN)"]

# Bot Core to Infrastructure
bot_layer["bot.js"] > infrastructure_cluster["Azure Function App (Production)"]
bot_layer["bot.js"] > infrastructure_cluster["Bot Emulator (Local Dev)"]

# Database Relationships
database_layer["FEEDBACKDB_NAME (Auth/PIN)"] > database_layer["customer_emaildomain Table"]

# Database to Power BI
database_layer["SQL Server - Primary Database (DB_NAME)"] > PowerBI("Power BI Dashboard (External)", fill_color="#0065b0", color="#fff", label="DashboardUrl")

# Style adjustments for specific nodes
bot_layer["Guard Clauses"].style = "stroke:blue,stroke-width:2px"
database_layer["FEEDBACKDB_NAME (Auth/PIN)"].style = "fill:#f8d7da,stroke:red"
bot_layer["Dialog Flows"].style = "stroke:green,stroke-width:2px"

# Add notes for key patterns
diagram.note("Guard Clauses & Auth Checkpoints", bot_layer["Guard Clauses"], fill_color="#fffacd", color="black", fontsize=12, align="center")
diagram.note("Interpreter Pattern", presentation_layer["Email Parser"], fill_color="#f0fff0", color="black", fontsize=12, align="center")
diagram.note("Strategy Pattern (Logic/Presentation)", presentation_layer["botdisplay.js"], fill_color="#e0e0e0", color="black", fontsize=12, align="center")

# Finalize and save
diagram.save("MAAV1_Architecture.svg")
print("Diagram 'MAAV1_Architecture.svg' generated successfully.")