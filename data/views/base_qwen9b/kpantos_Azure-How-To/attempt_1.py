from diagrams import Diagram, Cluster
from diagrams.aws.compute import VM, EC2
from diagrams.aws.network import APIManagement, ApplicationGateway, InternetGateway
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.web import AppService
from diagrams.azure.iot import BotServices
from diagrams.programming.language import Python
from diagrams.onprem.database import MySQL
from diagrams.onprem.iac import ARM
from diagrams.onprem.security import Kerberos
from diagrams.generic import Cloud, Certificate, Firewall
from diagrams.programming.framework import Flask
from diagrams.onprem.network import DNS

with Diagram("Azure Hybrid Security Architecture", show=False):
    with Cluster("Guide A: Hybrid Identity Integration"):
        with Cluster("Cloud Side (Azure)"):
            apim = APIManagement("Azure APIM")
            azure_ad = ActiveDirectory("Azure AD")
            bot_service = BotServices("Azure Bot Service")
            app_service = AppService("App Service (Bot Host)")
            certificate = Certificate("Let's Encrypt Cert")

        with Cluster("Simulated On-Premise Environment"):
            domain_controller = VM("Domain Controller (VM)")
            spn_config = Kerberos("SPN/Kerberos Config")
            iis_server = VM("IIS Web Server (Legacy API)")
            backend_db = MySQL("Internal DB")

        with Cluster("Connectivity & Trust"):
            connector = Cloud("App Proxy Connector")
            internet = InternetGateway("Internet")
            waf = Firewall("WAF")

        # Connections for Guide A
        internet >> apim
        azure_ad >> apim
        apim >> connector
        connector >> backend_db
        connector >> iis_server
        iis_server >> backend_db
        spn_config >> iis_server
        azure_ad >> azure_ad

        # Connections for Guide B (Bot Protection)
        internet >> waf
        waf >> app_service
        app_service >> bot_service
        app_service >> certificate
        bot_service >> app_service

        # Relationships between concepts
        apim -- "OAuth/JWT" -- bot_service
        apim -- "Proxy Pass-Through" -- connector
        waf -- "SSL Termination" -- app_service
        connector -- "Constrained Delegation" -- iis_server
        certificate -- "DNS-01 Validation" -- app_service

        # Infrastructure as Code
        with Cluster("Infrastructure as Code"):
            arm_template = ARM("ARM Template (Simulation)")
            win_acme = Python("Win-Acme Script")

        arm_template >> iis_server
        arm_template >> domain_controller
        win_acme >> certificate

    with Cluster("Legend"):
        legend = Cloud("Legend: Azure Components")
        legend2 = Cloud("Legend: On-Prem/Simulated")
        legend3 = Cloud("Legend: Security & IaC")