


from diagrams import Diagram, Edge
from diagrams.onprem.network import Internet
from diagrams.onprem.server import Server
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.processors import Boundary
from diagrams.onprem.network import Nginx
from diagrams.onprem.iac import Ansible

with Diagram("PlugIt Architecture", direction="LR", filename="plugit_architecture", outformat="png", show=False):
    # External actor
    user = Internet("EBU.io User\nBrowser")

    # Client-side frontend stack (standalone proxy example)
    frontend = Nginx("Frontend Shell\n(Django templates + Bootstrap 3.3.5)")
    jquery = Server("jQuery 2.1.4")
    backbone = Server("Backbone.js\n(Model/Collection/View/Router)")
    icheons = Server("Ionicons 2.0.0")
    css = Server("plugIt-standalone.css")

    # Service layer
    flask_service = Server("Flask Service Layer\nplugit/", label_justif="center")

    # Proxy layer
    proxy = Boundary("Django Proxy Layer\nplugit_proxy/", Note="", NoteColor="slateblue")
    real_user_mode = Server("Real-User Mode\nPIAPI_REALUSERS=True")
    org_mode = Server("Org Mode\nPIAPI_ORGAMODE=True")
    proxy_mode = Server("Proxy Mode\nPIAPI_PROXYMODE=True")
    django_templates = Server("plugItBase.html\nplugItBase-menu.html")
    cache = Server("Cache\n(by user / orga / query / template)")
    mail_pop3 = Server("POP3 Mailbox\ncheck_mail command")

    # Backend data stores
    sql_db = PostgreSQL("SQLDB\nSQLALCHEMY_URL")

    # User-facing endpoints
    ping = Server("/ping")
    version = Server("/version")
    meta = Server("/meta/<action>")
    template = Server("/template/<action>")
    action = Server("/action/<action>")
    media = Server("/media/<name>")
    mail_endpoint = Server("/mail")

    # Proxy internal components
    session_mgmt = Server("Session\nX-Plugitsession-<key>")
    auth = Server("Auth & User Mgmt")

    # Action library components
    action_loader = Server("Action Registry\nload_actions()")
    authorization = Server("Authorization\nonly_logged_user / only_member_user / only_admin_user")
    user_info = Server("User Data Injection\nuser_info()")
    responses = Server("ActionView\nRedirect / SendFile / SetSession / JSON")
    crosscutting = Server("Cross-Cutting\ncache / json_only / etag / crossdomain")

    # Client library
    client = Server("PlugIt Client\nplugit.py")

    # Connect frontend
    user >> frontend
    frontend >> jquery
    frontend >> backbone
    frontend >> icheons
    frontend >> css

    # Connect backend layers
    flask_service >> action_loader
    flask_service >> authorization
    flask_service >> user_info
    flask_service >> responses
    flask_service >> crosscutting
    action_loader >> ping
    action_loader >> version
    action_loader >> mail_endpoint
    action_loader >> meta
    action_loader >> template
    action_loader >> action
    action_loader >> media

    # Proxy connects to service
    proxy >> flask_service
    proxy >> sql_db
    proxy >> real_user_mode
    proxy >> org_mode
    proxy >> proxy_mode
    proxy >> django_templates
    proxy >> cache
    proxy >> mail_pop3

    # Proxy internal wiring
    action >> real_user_mode
    action >> org_mode
    action >> proxy_mode
    action >> session_mgmt
    action >> auth
    session_mgmt >> auth
    auth >> sql_db
    cache >> session_mgmt
    mail_pop3 >> cache

    # Connect client to proxy
    client >> proxy
    client >> action
    client >> meta
    client >> template
    client >> mail_endpoint

    # Service endpoints
    proxy >> ping
    proxy >> version
    proxy >> meta
    proxy >> template
    proxy >> action
    proxy >> media

    # Mail handling
    mail_endpoint >> mail_pop3
    mail_pop3 >> sql_db

    # Show metadata notes
    with proxy:
        Note("Proxy modes: real-user / org-mode / proxyMode (raw HTML pass-through)")
        Note("Caching keyed by user, orga, query path, template hash")
        Note("Session propagation via cookies/headers")

    with flask_service:
        Note("Decorator-driven action API: @action, @only_*_user, @user_info")
        Note("Responses: PlugItRedirect, PlugItSendFile, PlugItSetSession, JSON, strings")
        Note("Protocol: /meta/<action>, /template/<action>, /action/<action>")

    client >> proxy

    # Output reminder
    print("Architecture diagram generated: plugit_architecture.png")