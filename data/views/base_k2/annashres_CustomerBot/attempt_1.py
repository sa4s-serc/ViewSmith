from diagrams import Diagram, Edge
from diagrams.azure.compute import FunctionApps
from diagrams.azure.database import SQL
from diagrams.azure.integration import LogicApps
from diagrams.azure.ml import BotServices
from diagrams.azure.network import PublicIpAddresses
from diagrams.azure.web import AppServices
from diagrams.onprem.analytics import PowerBI
from diagrams.onprem.container import Docker
from diagrams.onprem.database import MSSQL
from diagrams.onprem.network import Teams
from diagrams.onprem.network import WebChat
from diagrams.onprem.vcs import Github
from diagrams.saas.chat import Slack


with Diagram("MAAV-1 Customer Bot - Comprehensive Architecture", filename="customer_bot.png", direction="LR"):
    github = Github("Github Repository")
    docker = Docker("Docker Container")
    azure_vm = FunctionApps("Azure Function App")
    bot_svc = BotServices("Azure Bot Service")
    sql_main = SQL("Azure SQL: main")
    sql_auth = SQL("Azure SQL: auth")
    sql_customer = MSSQL("SQL: WeeklyCustomerExperienceReportv13")
    public_ip = PublicIpAddresses("Public IP")
    app_service = AppServices("App Service (web)")
    logic = LogicApps("Logic Apps (email trigger)")
    powershell = PowerBI("PowerBI Dashboard")
    teams = Teams("Microsoft Teams")
    webchat = WebChat("Web Chat")
    slack = Slack("Slack / Email")

    github >> Edge(label="code / artifacts") >> docker
    docker >> Edge(label="deploys") >> azure_vm
    azure_vm >> Edge(label="hosts") >> bot_svc
    bot_svc >> Edge(label="Bot Framework SDK") >> bot_svc
    bot_svc >> Edge(color="blue", label="conversations") >> sql_main
    bot_svc >> Edge(color="red", label="PIN auth") >> sql_auth
    bot_svc >> Edge(color="green", label="company match") >> sql_customer
    bot_svc >> Edge(color="purple", label="dashboard link") >> powershell
    bot_svc << Edge(color="blue", label="Azure AI") << bot_svc
    bot_svc >> Edge(color="orange", label="bot URL / webhook") << public_ip
    teams >> Edge(color="orange", label="Teams Channel") >> bot_svc
    webchat >> Edge(color="orange", label="Web Chat Channel") >> bot_svc
    slack >> Edge(color="orange", label="Email Channel") >> logic
    logic >> Edge("triggers batch entry") >> bot_svc
    bot_svc << Edge("save conversation", label="json") >> sql_main
    bot_svc << Edge("fuzzy match", label="fuse.js") >> sql_customer
    bot_svc << Edge("verify PIN", label="app_authcodes") >> sql_auth