from diagrams import Diagram, Container, Service
from diagrams.azure.compute import FunctionApps
from diagrams.azure.database import SQLDatabases
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.integration import LogicApps, ServiceBus
from diagrams.azure.iot import DigitalTwins
from diagrams.azure.web import AppServicePlans
from diagrams.onprem.analytics import PowerBi
from diagrams.onprem.chat import BotServices
from diagrams.onprem.security import Firewall
from diagrams.onprem.storage import BlobStorage
from diagrams.programming.framework import Flask
from diagrams.programming.other import Custom
from diagrams.saas.chat import Teams

with Diagram("Microsoft COVID-19 Back to Work Solution", direction="TB", show_info=False):
    with Container("Presentation Layer"):
        User = Custom("User")
        HealthcareBot = BotServices("Microsoft Healthcare Bot")
        TeamsChannel = Teams("Teams Channel")
        WebChat = Custom("Web Chat Container")

    with Container("Authentication & Access"):
        AD = ActiveDirectory("Azure Active Directory")
        Firewall = Firewall("Azure Firewall")

    with Container("Application Layer (Serverless)") as app_layer:
        APIGW = Custom("API Gateway")
        WithWorkFuncs = FunctionApps("BackToWorkFunctions")
        SelfMonFuncs = FunctionApps("SelfMonitoring")

        NotificationHelper = Custom("NotificationHelper")
        DbHelper = Custom("DbHelper (Reflection)")
        LogicAppTriggers = LogicApps("Logic Apps / Triggers")

    with Container("Data & Storage Layer"):
        SQLDB = SQLDatabases("Azure SQL Database")
        BlobStore = BlobStorage("Azure Blob Storage (QR Codes)")
        PowerBi = PowerBi("Power BI")

    with Container("External Systems"):
        HRSystems = Custom("HR / Clinical Systems")

    # User Interactions
    User >> HealthcareBot
    User >> WebChat

    # Authentication Flow
    HealthcareBot >> AD
    User >> AD >> Firewall >> HealthcareBot

    # Bot Logic & API Gateway
    HealthcareBot >> APIGW

    # Function Calls (API Gateway)
    APIGW >> WithWorkFuncs
    APIGW >> SelfMonFuncs

    # Internal Processing
    WithWorkFuncs >> NotificationHelper
    SelfMonFuncs >> DbHelper

    # Data Persistence (Reflection Pattern)
    DbHelper >> SQLDB

    # Notification Chain
    NotificationHelper >> LogicAppTriggers
    LogicAppTriggers >> TeamsChannel

    # Storage & Reporting
    SelfMonFuncs >> BlobStore
    SQLDB >> PowerBi

    # Interoperability
    SQLDB -.-> HRSystems

    # Styling
    style(HealthcareBot, fill_color="#f3f2f1", stroke_color="#0078d4")
    style(WithWorkFuncs, fill_color="#faf9f8", stroke_color="#0078d4")
    style(SelfMonFuncs, fill_color="#faf9f8", stroke_color="#0078d4")
    style(DbHelper, fill_color="#fff6e0", stroke_color="#d68910")
    style(NotificationHelper, fill_color="#fff6e0", stroke_color="#d68910")
    style(SQLDB, fill_color="#e6eff5", stroke_color="#0078d4")
    style(PowerBi, fill_color="#f2c811", stroke_color="#333333")