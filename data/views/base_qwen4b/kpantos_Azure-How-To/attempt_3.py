from diagrams.azure.network import ApplicationGateway
from diagrams.azure.web import AppServiceDomains
from diagrams.azure.compute import AppServices
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.integration import APIManagement
from diagrams.azure.security import Sentinel
from diagrams.onprem.network import ApplicationProxy
from diagrams.onprem.network import Apache
from diagrams.onprem.database import MySQL
from diagrams.programming.flowchart import StartEnd, Process, Decision
from diagrams.aws.general import Internet

# Define the diagram
with StartEnd("Azure Security & Identity Integration Analysis", "End"):

    # ==========================================
    # Scenario A: Secure On-Premises APIs (Kerberos)
    # ==========================================
    # Internet Access
    internet = Internet(label="Internet")
    apim = APIManagement(label="Azure API Management (APIM)")
    proxy_connector = ApplicationProxy(label="Application Proxy Connector")
    onprem_iis = Apache(label="On-Prem IIS (Kerberos)")
    onprem_db = MySQL(label="On-Prem MySQL")
    azure_ad = ActiveDirectory(label="Azure AD")

    # Identity Validation Flow (APIM Layer)
    internet >> apim
    apim >> Decision("Validate JWT")
    Decision("Valid JWT?" True) >> proxy_connector
    Decision("Valid JWT?" False) >> Sentinel(label="Threats Blocked")

    # Network Layer Flow (Application Proxy)
    proxy_connector >> onprem_iis
    onprem_iis >> onprem_db

    # ==========================================
    # Scenario B: Securing Bots via WAF
    # ==========================================
    # Frontend
    app_gateway = ApplicationGateway(label="App Gateway (WAF)")
    ssl_cert = AppServiceDomains(label="SSL Cert (Let's Encrypt)")
    
    # Backend
    bot_service = AppServices(label="Bot Framework App")

    # WAF & SSL Flow
    internet >> app_gateway
    app_gateway >> ssl_cert
    ssl_cert >> bot_service

    # ==========================================
    # Identity & Infrastructure Connections
    # ==========================================
    # Identity Integration
    azure_ad >> apim
    azure_ad >> bot_service
    azure_ad >> proxy_connector
    
    # IaC & Deployment
    iac = Process(label="Deployment (ARM/Powershell)")
    iac >> onprem_iis
    iac >> bot_service
    iac >> apim

    # Data Flow
    onprem_db >> onprem_iis
    bot_service >> Process(label="User Action")