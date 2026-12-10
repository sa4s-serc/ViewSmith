from diagrams.aws.network import CloudFront
from diagrams.azure.network import ApplicationGateway
from diagrams.azure.compute import AppServices
from diagrams.onprem.iac import Ansible
from diagrams.onprem.network import Apache
from diagrams.onprem.queue import ActiveMQ
from diagrams.onprem.database import Cassandra
from diagrams.programming.flowchart import StartEnd, Decision, Process
from diagrams.programming.network import Internet, Subnet, Router
from diagrams.azure.identity import ActiveDirectory

# Define the diagram
with StartEnd("Azure Hybrid Security Architecture", "End"):

    # Internet and Public Access
    internet = Internet(label="Internet")
    cloudfront = CloudFront(label="CloudFront CDN")
    app_gateway = ApplicationGateway(label="App Gateway (WAF)")
    
    # Azure Cloud Infrastructure
    azure_network = Subnet(label="Azure VNet")
    app_service_bot = AppServices(label="Bot Service (Echo Bot)")
    app_service_api = AppServices(label="API Service (WAF Scenario)")
    
    # On-Premises Infrastructure
    onprem_domain_controller = Router(label="Domain Controller")
    onprem_iis = Apache(label="IIS Backend (Kerberos)")
    onprem_mq = ActiveMQ(label="Message Queue")
    onprem_db = Cassandra(label="Data Store")
    onprem_gateway = Router(label="Application Gateway")
    
    # Identity and Management
    azure_ad = ActiveDirectory(label="Azure Active Directory")
    apim = ApplicationGateway(label="API Management (APIM)")
    
    # Infrastructure as Code
    iac = Ansible(label="Infrastructure as Code (Ansible)")

    # Draw connections for the WAF/Bot Scenario
    internet >> cloudfront
    cloudfront >> app_gateway
    app_gateway >> app_service_bot
    
    # Draw connections for the Kerberos/API Scenario
    internet >> cloudfront
    cloudfront >> apim
    apim >> onprem_gateway
    onprem_gateway >> onprem_db
    onprem_gateway >> onprem_iis
    
    # Identity Management Flow
    azure_ad >> azure_network
    azure_ad >> apim
    azure_ad >> app_service_bot
    azure_ad >> app_service_api
    
    # Infrastructure as Code Management
    iac >> onprem_domain_controller
    iac >> onprem_iis
    iac >> onprem_mq
    iac >> onprem_db
    
    # Internal Communication
    onprem_mq >> onprem_iis
    onprem_iis >> onprem_db
    onprem_db >> onprem_iis