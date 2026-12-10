from diagrams import Diagram, Cluster, Node
from diagrams.aws.compute import EC2
from diagrams.aws.network import InternetGateway, VPC, RouteTable
from diagrams.aws.security import WAF
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.web import APIManagement, AppService
from diagrams.azure.network import ApplicationGateway
from diagrams.azure.iot import BotServices
from diagrams.onprem.iac import ARM
from diagrams.onprem.inmemory import ActiveDirectoryDomainServices
from diagrams.onprem.iis import WebServer
from diagrams.generic import Cloud
from diagrams.programming.language import Python
from diagrams.programming.framework import FastAPI

with Diagram("Azure Hybrid Security & Bot Protection Architecture", show=False, direction="TB"):

    # Guide A: Hybrid Identity Integration
    with Cluster("Guide A: Exposing Kerberos-Protected APIs"):
        
        # Cloud Environment
        with Cluster("Azure Public Cloud"):
            azure_ad = ActiveDirectory("Azure AD")
            apim = APIManagement("Azure APIM")
            
            # Proxy Logic
            app_proxy = Cloud("App Proxy Connector")
            
        # Simulated On-Premise Environment (via ARM)
        with Cluster("Simulated On-Premise (IaaS)"):
            domain_controller = ActiveDirectoryDomainServices("Domain Controller")
            spn_config = Cloud("SPN Configuration")
            iis_server = WebServer("IIS Legacy API")
            backend_db = Cloud("Internal DB")
            
        # Connectivity & Trust Flow
        with Cluster("Connectivity & Trust"):
            internet = InternetGateway("Internet")
            vpc = VPC("VPC / Network")
            route_table = RouteTable("Route Table")
            
        # Infrastructure as Code
        arm_template = ARM("ARM Template")

        # Connections - Guide A
        internet >> apim
        
        azure_ad >> apim
        apim -- "OAuth/JWT Validation" -- app_proxy
        
        # The Proxy connects to the simulated on-prem
        app_proxy >> iis_server
        
        # Kerberos Logic
        spn_config -> iis_server
        spn_config -- "Constrained Delegation" -- iis_server
        
        iis_server >> backend_db
        
        # Deployment Logic
        arm_template >> domain_controller
        arm_template >> iis_server

    # Guide B: Bot Service Hardening
    with Cluster("Guide B: Securing Bots with WAF"):
        
        # Frontend Security Layer
        with Cluster("Frontend Security Layer"):
            internet_bot = InternetGateway("Internet")
            waf = ApplicationGateway("App Gateway + WAF")
            ssl_cert = Cloud("Let's Encrypt Cert (DNS-01)")
            
        # Backend Service Layer
        with Cluster("Backend Service Layer"):
            app_service = AppService("App Service")
            bot_logic = BotServices("Azure Bot Service")

        # Operations & Automation
        with Cluster("Operations & Automation"):
            win_acme = Python("Win-Acme Script")

        # Connections - Guide B
        internet_bot >> waf
        waf -- "SSL Termination & WAF" -- app_service
        app_service >> bot_logic
        
        # Certificate Management
        win_acme -- "DNS-01 Validation" -- ssl_cert
        app_service >> ssl_cert

    # Styling
    azure_ad_style = "Azure AD"
    apim_style = "API Gateway"
    waf_style = "WAF"
    legacy_style = "Legacy"
    bot_style = "Bot"

    # Drawing specific connections with labels
    apim -- "OAuth/JWT Validation" -- app_proxy
    app_proxy -- "Constrained Delegation" -- iis_server
    waf -- "SSL Termination" -- app_service
    win_acme -- "DNS-01 Validation" -- ssl_cert