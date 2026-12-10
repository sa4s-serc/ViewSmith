from diagrams import Diagram, Edge, Cluster
from diagrams.azure.compute import FunctionApps
from diagrams.azure.database import SQL
from diagrams.azure.ml import BotServices
from diagrams.azure.network import PublicIpAddresses
from diagrams.azure.web import AppServices
from diagrams.onprem.analytics import PowerBI
from diagrams.onprem.database import MSSQL
from diagrams.saas.chat import Teams
from diagrams.onprem.container import Docker
from diagrams.onprem.vcs import Github


with Diagram("MAAV-1 Customer Bot - Comprehensive Architecture", filename="customer_bot.png", direction="LR"):
    with Cluster("Application Layer"):
        bot_svc = BotServices("Azure Bot Service")
        bot_logic = Docker("Docker Container\n(bot.js / botdisplay.js / index.js)")
        app_service = AppServices("App Service (web)")

    github = Github("Github Repository")
    azure_vm = FunctionApps("Azure Function App")

    sql_main = SQL("Azure SQL: main\n(conversations)")
    sql_auth = SQL("Azure SQL: auth\n(app_authcodes)")
    sql_customer = MSSQL("WeeklyCustomerExperienceReportv13")

    teams = Teams("Microsoft Teams")
    webchat = PublicIpAddresses("Web Chat / Bot Framework")
    email = PublicIpAddresses("Outlook Email Channel")

    powershell = PowerBI("PowerBI Dashboard")
    public_ip = PublicIpAddresses("Public IP")

    github >> Edge(label="code / artifacts") >> bot_logic
    bot_logic >> Edge(label="deploys") >> azure_vm
    azure_vm >> Edge(label="hosts") >> app_service
    app_service >> Edge(label="serves") >> bot_svc

    bot_svc >> Edge(color="blue", label="conversations / JSON\nsave\nusp_insert_conversation_from_bot") >> sql_main
    bot_svc >> Edge(color="red", label="PIN auth\nverify") >> sql_auth
    bot_svc >> Edge(color="green", label="company match\n(fuzzy, fuse.js)") >> sql_customer
    bot_svc >> Edge(color="purple", label="dashboard link") >> powershell
    bot_svc << Edge(color="orange", label="bot URL / webhook") >> public_ip

    teams >> Edge(color="orange", label="Teams Channel") >> bot_svc
    webchat >> Edge(color="orange", label="Web Chat Channel") >> bot_svc
    email >> Edge(color="orange", label="Email Channel") >> bot_svc

    bot_svc >> Edge(color="gray", label="batch entry / template validation\n(email chain parsing)") >> bot_svc
    bot_svc >> Edge(color="gray", label="interactive waterfall\nselectAction -> auth -> data entry") >> bot_svc

    with Cluster("Deployment & Code"):
        github2 = Github("Github Repository")
        code = Docker("Docker Container\n(bot.js / botdisplay.js / index.js)")
        code >> Edge(label="builds / deploys") >> azure_vm
