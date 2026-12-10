# PlugIt Architecture

```python
from diagrams import Diagram, Edge
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.network import Internet
from diagrams.programming.framework import Django, Flask
from diagrams.generic.os import Linux


with Diagram("PlugIt Architecture", direction="LR", filename="plugit_architecture", outformat="png", show=False):
    # External actor
    user = Internet("EBU.io User\nBrowser")

    # Frontend stack (standalone proxy example, vendored assets)
    frontend = Django("Frontend Shell\n(Django templates + jQuery 2.1.4 + Bootstrap 3.3.5 + Backbone.js + Ionicons 2.0.0)")
    css = Linux("plugIt-standalone.css\n(custom CSS)")

    # Service layer
    flask_service = Flask("Flask Service Layer\nplugit/\ndecorator-driven action API")

    # Proxy layer
    proxy = Django("Django Proxy Layer\nplugit_proxy/\nauth / caching / mail / rendering")

    # Backend data stores
    sql_db = PostgreSQL("SQLDB\n(SQLALCHEMY_URL)\nuser / orga / cache data")

    # Endpoint protocol nodes
    ping = Linux("/ping\nhealth check")
    version = Linux("/version")
    mail_ep = Linux("/mail\nPOP3 replies")
    meta = Linux("/meta/<action>\nJSON meta: perms / cache / format")
    template = Linux("/template/<action>\nHTML template")
    action_ep = Linux("/action/<action>\naction execution")
    media = Linux("/media/<name>\nstatic files")

    # Cross-cutting service internals
    action_loader = Linux("Action Registry\nload_actions()\nroute from signatures")
    authorization = Linux("Authorization\nonly_logged_user / only_member_user /\nonly_admin_user / org variants")
    user_info = Linux("User Data Injection\nuser_info()\nebuio_u_* query params")
    responses = Linux("ActionView\nRedirect / SendFile / SetSession /\nJSON / strings")
    crosscutting = Linux("Cross-Cutting Concerns\ncache / json_only / xml_only /\netag / crossdomain /\naddress_in_networks")

    # Proxy internals
    session_mgmt = Linux("Session Management\nX-Plugitsession-<key>\ncookies / headers")
    auth = Linux("Auth & User Management\nreal-user mode (PIAPI_REALUSERS)\norg-mode (PIAPI_ORGAMODE)")
    cache = Linux("Cache\nkeyed by user / orga / query /\ntemplate hash")
    mail_pop3 = Linux("POP3 Mailbox\ncheck_mail command\nAES-128-CFB, base64, HMAC-SHA512")

    # Client library
    client = Linux("PlugIt Client\nplugit.py\nplugin / facade")
    actions = Linux("Action Functions\n@action(route, template)")

    # Connect frontend
    user >> frontend
    frontend >> css
    frontend >> proxy  # Django renders proxy shell

    # Service internals
    actions << flask_service >> action_loader
    action_loader >> authorization
    action_loader >> user_info
    action_loader >> responses
    action_loader >> crosscutting
    flask_service >> ping
    flask_service >> version
    flask_service >> mail_ep
    flask_service >> meta
    flask_service >> template
    flask_service >> action_ep
    flask_service >> media

    # Proxy connects to service & data
    proxy >> flask_service  # JSON protocol over HTTP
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
    session_mgmt >> cache
    cache >> sql_db
    proxy >> mail_pop3
    mail_pop3 >> cache
    mail_pop3 >> sql_db

    # Client connects to proxy and protocol
    client >> proxy
    client >> action_ep
    client >> meta
    client >> template
    client >> mail_ep

    # Notes on modes / non-functional qualities
    with proxy:
        Edge(proxy, note="Modes: real-user / org-mode / proxyMode (PIAPI_PROXYMODE)\nProxyMode: raw HTML forwarded without rendering", style="note")
        Edge(proxy, note="Caching keyed by user, orga, query path, template hash", style="note")
        Edge(proxy, note="Session propagation via cookies and headers", style="note")
    with flask_service:
        Edge(flask_service, note="Security: network restrictions, API-key checks, CSRF tokens", style="note")
        Edge(flask_service, note="Special-result pattern for HTTP semantics", style="note")
        Edge(flask_service, note="Meta-driven extensibility: /meta JSON drives access control, caching, output format", style="note")
    with client:
        Edge(client, note="Facade/plugin pattern: single client class", style="note")
```