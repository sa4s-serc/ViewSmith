from diagrams import Diagram, Container, SubContainer, Cloud
from diagrams.azure.compute import FunctionApps
from diagrams.azure.database import SQLDatabases
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.storage import BlobStorage
from diagrams.azure.iot import DigitalTwins
from diagrams.azure.web import AppServicePlans
from diagrams.onprem.analytics import PowerBi
from diagrams.onprem.chat import BotServices
from diagrams.onprem.security import Firewall
from diagrams.programming.framework import Flask
from diagrams.programming.other import Custom
from diagrams.saas.chat import Teams
from diagrams.aws.integration import SNS, Email
from diagrams.gcp.ml import DataLabelingService

with Diagram("Microsoft COVID-19 Back to Work Solution", direction="TB", show_info=False):
    with SubContainer("Presentation Layer"):
        User = Custom("User", shape="person")
        HealthcareBot = BotServices("Microsoft Healthcare Bot")
        TeamsChannel = Teams("Teams Channel")
        WebChat = Custom("Web Chat Container", shape="container")

    with SubContainer("Authentication & Security"):
        AD = ActiveDirectory("Azure Active Directory")
        Firewall = Firewall("Azure Firewall")

    with SubContainer("Application Layer (Serverless)") as app_layer:
        # Function Apps
        BackToWorkFuncs = FunctionApps("BackToWorkFunctions", shape="process")
        SelfMonFuncs = FunctionApps("SelfMonitoring", shape="process")
        
        # Helpers (Logical Components)
        NotificationHelper = Custom("NotificationHelper")
        DbHelper = Custom("DbHelper (Reflection)")
        
        # Triggers
        TimerTrigger = Custom("Timer Trigger (8:00 AM)")

    with SubContainer("Data & Storage Layer"):
        SQLDB = SQLDatabases("Azure SQL Database")
        BlobStore = BlobStorage("Azure Blob Storage (QR Codes)")
        PowerBi = PowerBi("Power BI Dashboard")

    with SubContainer("External Systems"):
        HRSystems = Custom("HR / Clinical Systems", shape="database")

    # --- User Interaction Flow ---
    User >> HealthcareBot
    User >> WebChat

    # --- Authentication Flow ---
    HealthcareBot >> AD
    User >> AD >> Firewall >> HealthcareBot

    # --- Bot & Function Invocation ---
    # Bot invokes functions via API Gateway (implicit in Azure Functions)
    HealthcareBot >> BackToWorkFuncs
    HealthcareBot >> SelfMonFuncs

    # --- Core Processing Logic ---
    # SelfMonFuncs handles data ingestion using DbHelper
    SelfMonFuncs >> DbHelper
    DbHelper >> SQLDB

    # BackToWorkFuncs handles scheduling and orchestration
    BackToWorkFuncs >> TimerTrigger

    # --- Notification Engine ---
    TimerTrigger >> NotificationHelper
    NotificationHelper >> TeamsChannel
    NotificationHelper >> Email("SendGrid Email")
    NotificationHelper >> SNS("SMS Notifications")

    # --- Data Persistence & Reporting ---
    SqlDB >> PowerBi
    SelfMonFuncs >> BlobStore

    # --- Interoperability ---
    SQLDB -.-> HRSystems

    # --- Styling for Clarity ---
    style(HealthcareBot, fill_color="#f3f2f1", stroke_color="#0078d4")
    style(BackToWorkFuncs, fill_color="#faf9f8", stroke_color="#0078d4")
    style(SelfMonFuncs, fill_color="#faf9f8", stroke_color="#0078d4")
    style(DbHelper, fill_color="#fff6e0", stroke_color="#d68910")
    style(NotificationHelper, fill_color="#fff6e0", stroke_color="#d68910")
    style(SQLDB, fill_color="#e6eff5", stroke_color="#0078d4")
    style(PowerBi, fill_color="#f2c811", stroke_color="#333333")
    style(TeamsChannel, fill_color="#6264a7", stroke_color="#ffffff", stroke_width=2)
    style(User, fill_color="#ffffff", stroke_color="#333333")