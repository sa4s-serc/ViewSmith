```python
from diagrams import Diagram, Component, Edge
from diagrams.aws.compute import EC2, EC2Instance, EC2AutoScaling, EC2ContainerRegistry, EC2SpotInstance
from diagrams.aws.network import VPC, VPCNetworkInterface, VPCPeering, VPCFlowLogs, VPCSubnet, VPCRouteTable
from diagrams.aws.identity import ActiveDirectory
from diagrams.aws.database import SQL, SQLDatabases, SQLDatawarehouse
from diagrams.aws.ml import MachineLearning, SageMaker, MachineLearningServiceWorkspaces
from diagrams.aws.integration import SNS, SQS, ServiceBus
from diagrams.aws.monitoring import CloudWatch
from diagrams.aws.storage import S3, S3Bucket, S3Object
from diagrams.aws.management import AzureResourceManager, AzureResourceGroup
from diagrams.aws.security import IAM, KeyVault, SecretsManager
from diagrams.azure.compute import AzureFunctions
from diagrams.azure.identity import AAD
from diagrams.azure.database import AzureSQL
from diagrams.azure.integration import LogicApps
from diagrams.azure.web import AppService
from diagrams.azure.identity import ActiveDirectoryConnectHealth
from diagrams.azure.integration import EventGrid
from diagrams.azure.monitoring import Prometheus
from diagrams.aws.analytics import PowerBI

with Diagram("Microsoft COVID-19 BackToWork", show_legend=True) as d:
    d.render_icon = True
    d.render_style = "filled"

    # Azure Functions Layer
    azure_functions = Component("Azure Functions Layer", fillcolor="#4A90D9", textcolor="white", fontsize=12)
    d.add(azure_functions)

    # Azure SQL Database Layer
    sql_db = Component("Azure SQL Database Layer", fillcolor="#50B88C", textcolor="white", fontsize=12)
    d.add(sql_db)

    # Power BI Layer
    power_bi = Component("Power BI Layer", fillcolor="#E67E22", textcolor="white", fontsize=12)
    d.add(power_bi)

    # Healthcare Bot (WebchatChannel)
    healthcare_bot = Component("Healthcare Bot (WebchatChannel)", fillcolor="#9B59B6", textcolor="white", fontsize=12)
    d.add(healthcare_bot)

    # Supporting Services
    sendgrid = Component("SendGrid (Email Delivery)", fillcolor="#3498DB", textcolor="white", fontsize=11)
    d.add(sendgrid)

    microsoft_teams = Component("Microsoft Teams", fillcolor="#1A1A1A", textcolor="white", fontsize=11)
    d.add(microsoft_teams)

    aad = Component("Azure Active Directory (AAD)", fillcolor="#2C3E50", textcolor="white", fontsize=11)
    d.add(aad)

    # Azure Functions Sub-components
    get_user_info = Component("GetUserInfo", fillcolor="#5DADE2", textcolor="white", fontsize=10)
    d.add(get_user_info)

    get_lab_test_info = Component("GetLabTestInfo", fillcolor="#5DADE2", textcolor="white", fontsize=10)
    d.add(get_lab_test_info)

    get_request_status = Component("GetRequestStatus", fillcolor="#5DADE2", textcolor="white", fontsize=10)
    d.add(get_request_status)

    get_symptoms_info = Component("GetSymptomsInfo", fillcolor="#5DADE2", textcolor="white", fontsize=10)
    d.add(get_symptoms_info)

    trigger_notification = Component("TriggerNotification", fillcolor="#5DADE2", textcolor="white", fontsize=10)
    d.add(trigger_notification)

    trigger_teams_notification = Component("TriggerTeamsNotification", fillcolor="#5DADE2", textcolor="white", fontsize=10)
    d.add(trigger_teams_notification)

    notification_helper = Component("NotificationHelper", fillcolor="#8E44AD", textcolor="white", fontsize=10)
    d.add(notification_helper)

    programmatic_trigger = Component("ProgrammaticTrigger", fillcolor="#8E44AD", textcolor="white", fontsize=10)
    d.add(programmatic_trigger)

    # Data Models
    user_info_model = Component("UserInfo Model", fillcolor="#34495E", textcolor="white", fontsize=10)
    d.add(user_info_model)

    lab_test_info_model = Component("LabTestInfo Model", fillcolor="#34495E", textcolor="white", fontsize=10)
    d.add(lab_test_info_model)

    request_status_model = Component("RequestStatus Model", fillcolor="#34495E", textcolor="white", fontsize=10)
    d.add(request_status_model)

    symptoms_info_model = Component("SymptomsInfo Model", fillcolor="#34495E", textcolor="white", fontsize=10)
    d.add(symptoms_info_model)

    teams_address_quarantine_model = Component("TeamsAddressQuarantineInfo", fillcolor="#34495E", textcolor="white", fontsize=10)
    d.add(teams_address_quarantine_model)

    # Data Storage
    sql_database = Component("Azure SQL Database", fillcolor="#16A085", textcolor="white", fontsize=11)
    d.add(sql_database)

    # FHIR Layer
    fhir_layer = Component("FHIR Persistence Layer", fillcolor="#27AE60", textcolor="white", fontsize=11)
    d.add(fhir_layer)

    # Power BI Template
    pbi_template = Component("Power BI Template", fillcolor="#E67E22", textcolor="white", fontsize=11)
    d.add(pbi_template)

    # Infrastructure as Code
    arm_templates = Component("ARM Templates", fillcolor="#7F8C8D", textcolor="white", fontsize=11)
    d.add(arm_templates)

    # Deployment Components
    deployment_script = Component("PowerShell Deployment", fillcolor="#7F8C8D", textcolor="white", fontsize=11)
    d.add(deployment_script)

    # Event-Driven Communication
    event_grid = Component("Event Grid", fillcolor="#16A085", textcolor="white", fontsize=11)
    d.add(event_grid)

    # Monitoring
    prometheus = Component("Prometheus", fillcolor="#34495E", textcolor="white", fontsize=11)
    d.add(prometheus)

    # Security
    aad_integration = Component("AAD Integration", fillcolor="#2C3E50", textcolor="white", fontsize=11)
    d.add(aad_integration)

    # Notification System
    email_notification = Component("Email Notifications (SendGrid)", fillcolor="#2980B9", textcolor="white", fontsize=11)
    d.add(email_notification)

    teams_notification = Component("Teams Notifications", fillcolor="#2980B9", textcolor="white", fontsize=11)
    d.add(teams_notification)

    # External Integrations
    external_systems = Component("External Systems", fillcolor="#95A5A6", textcolor="white", fontsize=11)
    d.add(external_systems)

    # Connections (Edges)
    # Azure Functions to SQL Database
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Power BI
    d.add(Edge(azure_functions, power_bi, style="dashed", color="#7F8C8D"))

    # Azure Functions to Healthcare Bot
    d.add(Edge(azure_functions, healthcare_bot, style="dashed", color="#7F8C8D"))

    # Azure Functions to SendGrid
    d.add(Edge(azure_functions, sendgrid, style="dashed", color="#7F8C8D"))

    # Azure Functions to Microsoft Teams
    d.add(Edge(azure_functions, microsoft_teams, style="dashed", color="#7F8C8D"))

    # Azure Functions to AAD
    d.add(Edge(azure_functions, aad, style="dashed", color="#7F8C8D"))

    # Azure SQL Database to FHIR Layer
    d.add(Edge(sql_db, fhir_layer, style="dashed", color="#7F8C8D"))

    # Azure SQL Database to Power BI
    d.add(Edge(sql_db, power_bi, style="dashed", color="#7F8C8D"))

    # Power BI to Azure SQL Database
    d.add(Edge(power_bi, sql_db, style="dashed", color="#7F8C8D"))

    # Healthcare Bot to Azure SQL Database
    d.add(Edge(healthcare_bot, sql_db, style="dashed", color="#7F8C8D"))

    # Healthcare Bot to Microsoft Teams
    d.add(Edge(healthcare_bot, microsoft_teams, style="dashed", color="#7F8C8D"))

    # SendGrid to Azure Functions
    d.add(Edge(sendgrid, azure_functions, style="dashed", color="#7F8C8D"))

    # Microsoft Teams to Azure Functions
    d.add(Edge(microsoft_teams, azure_functions, style="dashed", color="#7F8C8D"))

    # AAD to All Services
    d.add(Edge(aad, azure_functions, style="dashed", color="#7F8C8D"))
    d.add(Edge(aad, healthcare_bot, style="dashed", color="#7F8C8D"))

    # FHIR Layer to External Systems
    d.add(Edge(fhir_layer, external_systems, style="dashed", color="#7F8C8D"))

    # Event Grid to Azure Functions
    d.add(Edge(event_grid, azure_functions, style="dashed", color="#7F8C8D"))

    # Prometheus to Azure SQL Database
    d.add(Edge(prometheus, sql_db, style="dashed", color="#7F8C8D"))

    # AAD Integration to All Services
    d.add(Edge(aad_integration, azure_functions, style="dashed", color="#7F8C8D"))
    d.add(Edge(aad_integration, healthcare_bot, style="dashed", color="#7F8C8D"))

    # Email Notification to SendGrid
    d.add(Edge(email_notification, sendgrid, style="dashed", color="#7F8C8D"))

    # Teams Notification to Teams
    d.add(Edge(teams_notification, microsoft_teams, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (CRUD operations)
    d.add(Edge(azure_functions, sql_database, style="dashed", color="#7F8C8D"))

    # Azure Functions to FHIR Layer
    d.add(Edge(azure_functions, fhir_layer, style="dashed", color="#7F8C8D"))

    # Power BI to Azure SQL Database
    d.add(Edge(power_bi, sql_database, style="dashed", color="#7F8C8D"))

    # Healthcare Bot to Azure SQL Database
    d.add(Edge(healthcare_bot, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Data Collection)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Health Data Ingestion)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Health Status Assessment)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Patient Data Persistence)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Notification System)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Backend Logic)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Data Models)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Support Services)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Deployment)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Infrastructure)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Integration)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Security)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Monitoring)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Data Storage)
    d.add(Edge(azure_functions, sql_db, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Power BI)
    d.add(Edge(azure_functions, power_bi, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Healthcare Bot)
    d.add(Edge(azure_functions, healthcare_bot, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (SendGrid)
    d.add(Edge(azure_functions, sendgrid, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Microsoft Teams)
    d.add(Edge(azure_functions, microsoft_teams, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (AAD)
    d.add(Edge(azure_functions, aad, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (FHIR)
    d.add(Edge(azure_functions, fhir_layer, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Power BI)
    d.add(Edge(azure_functions, power_bi, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Healthcare Bot)
    d.add(Edge(azure_functions, healthcare_bot, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (SendGrid)
    d.add(Edge(azure_functions, sendgrid, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Microsoft Teams)
    d.add(Edge(azure_functions, microsoft_teams, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (AAD)
    d.add(Edge(azure_functions, aad, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (FHIR)
    d.add(Edge(azure_functions, fhir_layer, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Power BI)
    d.add(Edge(azure_functions, power_bi, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Healthcare Bot)
    d.add(Edge(azure_functions, healthcare_bot, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (SendGrid)
    d.add(Edge(azure_functions, sendgrid, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Microsoft Teams)
    d.add(Edge(azure_functions, microsoft_teams, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (AAD)
    d.add(Edge(azure_functions, aad, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (FHIR)
    d.add(Edge(azure_functions, fhir_layer, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Power BI)
    d.add(Edge(azure_functions, power_bi, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Healthcare Bot)
    d.add(Edge(azure_functions, healthcare_bot, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (SendGrid)
    d.add(Edge(azure_functions, sendgrid, style="dashed", color="#7F8C8D"))

    # Azure Functions to Azure SQL Database (Microsoft Teams)
    d.add(Edge(azure_functions, microsoft_teams,