from diagrams import Diagram, Edge
from diagrams.azure.identity import ActiveDirectory, EnterpriseApplications
from diagrams.azure.network import ApplicationGateway
from diagrams.azure.web import AppServices
from diagrams.azure.compute import VMWindows
from diagrams.azure.identity import AppRegistrations
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.generic.os import Windows
from diagrams.azure.monitor import Monitor


with Diagram("Azure-How-To: Hybrid Identity Integration & Edge Security Patterns", direction="LR"):
    # Part 1: Hybrid Identity Integration (Kerberos API via Application Proxy + APIM with KCD)
    user = Internet("Internet Users")
    ad = ActiveDirectory("Azure AD")
    enterprise_app = EnterpriseApplications("Enterprise App\n(Proxy Target)")
    app_proxy = ApplicationGateway("Application Proxy\n(Connectors)")
    api_manager = AppServices("API Management\n(APIM)")
    onprem_kerberos_api = Server("On-Prem API\n(Kerberos + KCD)")

    # Part 2: Edge Security for Bot (Application Gateway v2 + WAF)
    bot_gateway = ApplicationGateway("Application Gateway\n(v2 + WAF)")
    bot_app = AppServices("App Service\n(Bot Framework)")
    bot_service = Monitor("Azure Bot Service")
    dns = Server("DNS\n(External A Record)")

    # Relationships - Part 1
    user >> Edge(label="Users", color="lightblue") >> ad
    ad >> Edge(label="Enterprise App") >> enterprise_app
    ad >> Edge(label="App Registration") >> app_proxy
    app_proxy >> Edge(label="Proxy (Windows Integrated Auth / KCD)", color="green", style="dashed") >> enterprise_app
    api_manager >> Edge(label="validate-jwt policy\n(JWT + Audience + appid)", color="purple") >> enterprise_app
    api_manager >> Edge(label="Calls proxied API", color="green") >> onprem_kerberos_api
    onprem_kerberos_api >> Edge(color="green", style="dashed") >> enterprise_app

    # Relationships - Part 2
    user >> Edge(label="HTTPS requests") >> bot_gateway
    bot_gateway >> Edge(label="/api/messages") >> bot_app
    bot_app >> Edge(color="gray") >> bot_service
    dns >> Edge(label="A record", color="orange") >> bot_gateway
    bot_gateway >> Edge(label="TLS termination", color="orange") >> bot_app