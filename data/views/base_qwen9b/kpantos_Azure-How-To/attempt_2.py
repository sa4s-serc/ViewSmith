from diagrams import Diagram, Cluster
from diagrams.aws.compute import VM
from diagrams.aws.network import InternetGateway
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.web import APIManagement, AppService
from diagrams.azure.network import ApplicationGateway
from diagrams.azure.iot import BotServices
from diagrams.onprem.iac import ARM
from diagrams.onprem.security import Kerberos
from diagrams.generic import Cloud
from diagrams.programming.language import Python

with Diagram("Azure Hybrid Security & Bot Protection Architecture", show=False):
    
    # Guide A: Hybrid Identity Integration
    with Cluster("Guide A: Hybrid Identity Integration"):
        with Cluster("Azure Cloud Environment"):
            azure_ad = ActiveDirectory("Azure AD")
            apim = APIManagement("Azure API Management")
            app_proxy = Cloud("App Proxy Connector")

        with Cluster("Simulated On-Premise Environment (IaC)"):
            domain_controller = VM("Domain Controller (VM)")
            spn_config = Kerberos("SPN/Kerberos Config")
            iis_server = VM("IIS Web Server (Legacy API)")
            backend_db = Cloud("Internal Database")

        with Cluster("Connectivity & Trust Flow"):
            internet = InternetGateway("Internet")
            
        # Guide A Connections
        internet >> apim
        azure_ad >> apim
        apim >> app_proxy
        app_proxy >> iis_server
        iis_server >> backend_db
        spn_config >> iis_server
        
        # Infrastructure as Code for Guide A
        arm_template = ARM("ARM Template")
        arm_template >> domain_controller
        arm_template >> iis_server

    # Guide B: Bot Service Hardening
    with Cluster("Guide B: Securing Bots with WAF"):
        with Cluster("Frontend Security Layer"):
            internet_bot = InternetGateway("Internet")
            waf = ApplicationGateway("Application Gateway with WAF")
            ssl_cert = Cloud("Let's Encrypt Cert (DNS-01)")
            
        with Cluster("Backend Service Layer"):
            app_service_bot = AppService("App Service (Bot Host)")
            bot_logic = BotServices("Azure Bot Service")

        # Guide B Connections
        internet_bot >> waf
        waf >> app_service_bot
        app_service_bot >> bot_logic
        app_service_bot >> ssl_cert
        
        # Infrastructure as Code for Guide B
        win_acme = Python("Win-Acme Script")
        win_acme >> ssl_cert

    # Cross-Reference / Shared Concepts
    with Cluster("Architectural Patterns"):
        pattern_text = Cloud("Shared Patterns: Proxy, Delegation, Automation")

    # Styling
    azure_ad_style = "Azure AD"
    apim_style = "API Gateway"
    waf_style = "WAF"
    legacy_style = "Legacy"
    bot_style = "Bot"

    # Drawing specific connections with labels
    apim -- "OAuth/JWT Validation" -- app_proxy
    app_proxy -- "Constrained Delegation" -- iis_server
    waf -- "SSL Termination" -- app_service_bot
    win_acme -- "DNS-01 Validation" -- ssl_cert