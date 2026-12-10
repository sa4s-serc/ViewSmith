from diagrams import Diagram, Edge
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.network import Internet
from diagrams.programming.framework import Django
from diagrams.programming.framework import Flask
from diagrams.generic.os import Linux


with Diagram("PlugIt Architecture", direction="LR", filename="plugit_architecture", outformat="png", show=False):
    # External actor
    user = Internet("EBU.io User\nBrowser")

    # Frontend stack (standalone proxy example, vendored assets)
    frontend = Django("Frontend Shell\n(Django templates + jQuery 2.1.4 + Bootstrap 3.3.5 + Backbone.js + Ionicons 2.0.0)")
    css = Linux("plugIt-standalone.css")

    # Service layer
    flask_service = Flask("Flask Service Layer\nplugit/\ndecorator-driven action API")

    # Proxy layer
    proxy = Django("Django Proxy Layer\nplugit_proxy/\nauth / caching / mail / rendering")

    # Backend data stores
    sql_db = PostgreSQL("SQLDB\nSQLALCHEMY_URL")

    # Endpoint protocol nodes
    ping = Linux("/ping")
    version = Linux("/version")
    mail_ep = Linux("/mail")
    meta = Linux("/meta/<action>")
    template = Linux("/template/<action>")
    action_ep = Linux("/action/<action>")
    media = Linux("/media/<name>")

    # Cross-cutting service internals
    action_loader = Linux("Action Registry\nload_actions()")
    authorization = Linux("Authorization\nonly_logged_user / only_member_user / only_admin_user / org variants")
    user_info = Linux("User Data Injection\nuser_info()")
    responses = Linux("ActionView\nRedirect / SendFile / SetSession / JSON / strings")
    crosscutting = Linux("Cross-Cutting\ncache / json_only / xml_only / etag / crossdomain / address_in_networks")

    # Proxy internals
    session_mgmt = Linux("Session Management\nX-Plugitsession-<key> cookies/headers")
    auth = Linux("Auth & User Management\nreal-user / org-mode")
    cache = Linux("Cache\nkeyed by user / orga / query / template hash")
    mail_pop3 = Linux("POP3 Mailbox\ncheck_mail command\n(AES-128-CFB, base64, HMAC-SHA512)")

    # Client library
    client = Linux("PlugIt Client\nplugit.py")

    # Connect frontend
    user >> frontend
    frontend >> css

    # Service internals
    flask_service >> action_loader
    flask_service >> authorization
    flask_service >> user_info
    flask_service >> responses
    flask_service >> crosscutting
    action_loader >> ping
    action_loader >> version
    action_loader >> mail_ep
    action_loader >> meta
    action_loader >> template
    action_loader >> action_ep
    action_loader >> media

    # Proxy connects to service & data
    proxy >> flask_service
    proxy >> sql_db
    proxy >> ping
    proxy >> version
    proxy >> mail_ep
    proxy >> meta
    proxy >> template
    proxy >> action_ep
    proxy >> media

    # Proxy internal wiring
    proxy >> session_mgmt
    proxy >> auth
    proxy >> cache
    proxy >> mail_pop3
    session_mgmt >> auth
    auth >> sql_db
    cache >> session_mgmt
    mail_pop3 >> cache
    mail_ep >> mail_pop3
    mail_pop3 >> sql_db

    # Client connects to proxy and protocol
    client >> proxy
    client >> action_ep
    client >> meta
    client >> template
    client >> mail_ep

    # Notes on modes / non-functional qualities
    with proxy:
        Edge(proxy, note="Modes: real-user (PIAPI_REALUSERS) / org-mode (PIAPI_ORGAMODE) / proxyMode (PIAPI_PROXYMODE)", style="note")
        Edge(proxy, note="Caching keyed by user, orga, query path, template hash", style="note")
        Edge(proxy, note="Session propagation via cookies and headers", style="note")
    with flask_service:
        Edge(flask_service, note="Security: network restrictions, API-key checks, CSRF tokens", style="note")
        Edge(flask_service, note="Special-result pattern for HTTP semantics", style="note")
    with client:
        Edge(client, note="Meta-driven extensibility: /meta JSON drives access control, caching, output format", style="note")

    print("Architecture diagram generated: plugit_architecture.png")