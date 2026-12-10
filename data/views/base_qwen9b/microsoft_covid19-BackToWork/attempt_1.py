from diagrams import Diagram, Container, Service
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.database import RDS
from diagrams.onprem.storage import S3
from diagrams.aws.management import CloudFormation
from diagrams.onprem.security import Firewall
from diagrams.aws.network import APIGateway, Cognito
from diagrams.azure.compute import FunctionApps, AppServices
from diagrams.azure.database import SQLDatabases
from diagrams.onprem.iac import Terraform
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.integration import ServiceBus
from diagrams.azure.iot import DigitalTwins
from diagrams.onprem.analytics import PowerBi
from diagrams.saas.chat import Teams
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.framework import Flask
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.other import Custom, Commandline

with Diagram("Microsoft COVID-19 Back to Work Solution", show=False, direction="TB"):
    with Container("Client & Edge"):
        User = Custom("User")
        HealthcareBot = Service("Microsoft Healthcare Bot")
        TeamsChannel = Teams("Teams Channel")
        WebChatContainer = Custom("Web Chat Container")
        
        Firewall = Firewall("Azure Firewall")
        CognitoAuth = Cognito("Azure AD / Cognito")
        APIGateway = APIGateway("API Gateway")
        
    with Container("Azure Serverless Backend"):
        WithWorkFunctions = FunctionApps("BackToWorkFunctions")
        SelfMonitoring = FunctionApps("SelfMonitoring")
        
        NotificationHelper = Custom("NotificationHelper")
        DbHelper = Custom("DbHelper (Reflection)")
        
        ServiceBus = ServiceBus("Service Bus")
        LogicApps = Custom("Logic Apps / Triggers")
        
    with Container("Data & Storage Layer"):
        SQL = SQLDatabases("Azure SQL Database")
        Storage = S3("Azure Blob Storage")
        PowerBi = PowerBi("Power BI")
        
    with Container("External Systems"):
        ExistingSystems = Custom("Existing HR/Clinical Systems")
        
    User >> Firewall >> CognitoAuth
    Firewall >> HealthcareBot
    HealthcareBot >> TeamsChannel
    HealthcareBot >> APIGateway
    APIGateway >> WithWorkFunctions
    APIGateway >> SelfMonitoring
    
    WithWorkFunctions -.-> NotificationHelper
    SelfMonitoring -.-> DbHelper
    DbHelper >> SQL
    NotificationHelper >> ServiceBus
    ServiceBus >> LogicApps
    
    SelfMonitoring >> Storage
    SQL >> PowerBi
    SQL -.-> ExistingSystems
    
    style(HealthcareBot, fill_color="#ff9900", stroke_color="#333333")
    style(SQL, fill_color="#0078d4", stroke_color="#333333")
    style(WithWorkFunctions, fill_color="#0078d4", stroke_color="#333333")
    style(SelfMonitoring, fill_color="#0078d4", stroke_color="#333333")
    style(DbHelper, fill_color="#ffcc00", stroke_color="#333333")