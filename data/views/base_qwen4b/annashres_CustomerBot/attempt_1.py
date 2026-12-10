from diagrams import Cluster, Cloud, Box
from diagrams.aws.business import Chatbot as AWS_Chatbot
from diagrams.azure.compute import FunctionApps as Azure_FunctionApps
from diagrams.azure.database import SQL as Azure_SQL
from diagrams.onprem.database import MSSQL as OnPrem_MSSQL
from diagrams.programming.framework import NodeJS as NodeJS
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import StartEnd, LoopLimit
from diagrams.aws.management import Cloudwatch as AWS_Cloudwatch
from diagrams.k8s.controlplane import APIServer as K8s_APIServer

# Define the diagram title and style
diagram = Chatbot("MAAV-1: Microsoft Advanced Assistant Architecture", "https://www.w3.org/TR/site/)")

# Define clusters for logical grouping
bot_core = Cluster("Bot Core (Azure Functions)", "messages/bot.js")
rendering_layer = Cluster("Rendering & Display Abstraction", "botdisplay.js")
orchestration = Cluster("Orchestration & Entry Point", "messages/index.js")
database_layer = Cluster("Data Layer", "host.json")
infrastructure = Cluster("Infrastructure & CI/CD", "Deploy Pipeline")

# Add nodes to clusters
bot_core += NodeJS("bot.js (Core Engine)")
bot_core += AWS_Chatbot("Dialog Flows (/sayHello, /auth, /batchParser)")
bot_core += NodeJS("Sequelize/Tedious (ORM)")

rendering_layer += NodeJS("botdisplay.js")
rendering_layer += Box("Adaptive Cards Renderer")
rendering_layer += Box("Markdown Text Renderer")
rendering_layer += NodeJS("Email Parser (Interpreter Pattern)")

orchestration += NodeJS("index.js (Entry Point)")
orchestration += Box("Environment Detector (NODE_ENV)")

database_layer += OnPrem_MSSQL("SQL Server - Primary Database")
database_layer += NodeJS("dbconnection (Connection Pooler)")
database_layer += Box("FEEDBACKDB_NAME (Auth/PIN)")
database_layer += Box("customer_emaildomain Table")

infrastructure += K8s_APIServer("Azure Service Bus (Optional/Channel)")
infrastructure += Cloud("Azure Function App (Production)")
infrastructure += Cloud("Bot Emulator (Local Dev)")
infrastructure += Box("CI/CD Pipeline")
infrastructure += Box("runGulp.cmd")

# Draw connections with arrows
# Orchestration to Bot Core
orchestration["index.js"] > bot_core["bot.js"]

# Bot Core to Rendering Layer
bot_core["bot.js"] > rendering_layer["botdisplay.js"]
rendering_layer["botdisplay.js"] > rendering_layer["Adaptive Cards Renderer"]
rendering_layer["botdisplay.js"] > rendering_layer["Markdown Text Renderer"]

# Bot Core to Database
bot_core["bot.js"] > database_layer["dbconnection"]
database_layer["dbconnection"] > database_layer["OnPrem_MSSQL"]
database_layer["dbconnection"] > database_layer["FEEDBACKDB_NAME"]

# Bot Core to Infrastructure
bot_core["bot.js"] > infrastructure["Azure Function App"]
bot_core["bot.js"] > infrastructure["Bot Emulator"]

# Database Relationships
database_layer["OnPrem_MSSQL"] > database_layer["customer_emaildomain Table"]

# Style adjustments for specific nodes
bot_core["bot.js"].style = "stroke:black,stroke-width:2px"
bot_core["Dialog Flows"].style = "stroke:blue,stroke-width:2px"
database_layer["FEEDBACKDB_NAME"].style = "fill:#f8d7da,stroke:red"

# Add notes for key patterns
diagram.note("Guard Clauses & Auth Checkpoints", "bot_core", fill_color="yellow", color="black")
diagram.note("Interpreter Pattern", "rendering_layer", fill_color="yellow", color="black")
diagram.note("Strategy Pattern (Logic/Presentation)", "bot_core", fill_color="lightgreen", color="black")

# Finalize and save
diagram.save("MAAV1_Architecture.svg")
print("Diagram 'MAAV1_Architecture.svg' generated successfully.")