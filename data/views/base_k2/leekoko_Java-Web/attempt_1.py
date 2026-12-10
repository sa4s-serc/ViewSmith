import graphviz

dot = graphviz.Digraph(
    filename="leekoko_Java-Web_Architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
)

def style_node(name, color, label=None):
    node = dot.node(name, label or name, fillcolor=color, style="rounded,filled")
    return node

# ---- Documentation System (Knowledge Base Layer) ----
style_node("doc", "#E8F4FD", "Documentation System\n(doc/)")
style_node("docs", "#FFF4E0", "Advanced Topics\n(JVM, Shiro, Redis, Dubbo, HTTPS, WebSocket)")
style_node("knowDoc", "#E8F8E8", "Foundational Concepts\n(AOP, IOC, JDBC, Injection)")
style_node("proDoc", "#F8E8E8", "Project Walkthroughs\n(proDoc/)")

# ---- Practice Web Projects ----
boksys_nodes = [
    ("BookSys", "#D9E2F3", "BookSys\nJSP/Servlet/JDBC"),
    ("Online", "#D9E2F3", "Online\nJSP/Servlet/JNDI/MySQL"),
    ("Servlet_Test", "#D9E2F3", "Servlet_Test\nServlet/JSP + MySQL"),
    ("Session_T", "#D9E2F3", "Session_T\nServlet/JSP + MySQL"),
    ("Crawler", "#D9E2F3", "Crawler\nServlet + JQuery"),
    ("Email_Mass", "#D9E2F3", "Email_Mass\nServlet (QQ SMTP)"),
    ("RobotChat", "#D9E2F3", "RobotChat\nJSP + jQuery"),
    ("webserviceTest", "#D9E2F3", "webserviceTest\nJAX-WS/SOAP RPC"),
    ("shiroweb", "#D9E2F3", "shiroweb\nMaven + Shiro"),
    ("adaptive-loadbalance", "#D9E2F3", "adaptive-loadbalance\nApache Dubbo"),
    ("WorkTools", "#D9E2F3", "WorkTools\nTomcat 8.0.30"),
    ("trans_pro", "#D9E2F3", "trans_pro\nTranslation Pipeline"),
    ("badGenius", "#D9E2F3", "badGenius\nJVM Experiments"),
]

for name, color, label in boksys_nodes:
    style_node(name, color, label)

# ---- Embedded Tooling ----
style_node("Tomcat", "#FFD7D7", "Tomcat 8.0.30\n(embedded in WorkTools)")
style_node("Dubbo", "#D9FFD9", "Apache Dubbo Fork\n(dubbo-internal)")

# ---- Connect Documentation to Projects ----
for proj in ["BookSys", "Online", "Servlet_Test", "Session_T", "Crawler",
             "Email_Mass", "RobotChat", "webserviceTest", "shiroweb",
             "adaptive-loadbalance", "WorkTools", "trans_pro", "badGenius"]:
    dot.edge(proj, "doc", color="#B0B8C4", arrowhead="none")
    dot.edge(proj, "proDoc", color="#B0B8C4", arrowhead="none")

# ---- Connect Embedded Tooling ----
dot.edge("WorkTools", "Tomcat", color="#C0392B", arrowhead="vee")
dot.edge("adaptive-loadbalance", "Dubbo", color="#1E8449", arrowhead="vee")

# ---- Cross-cutting concerns / security notes (metadata) ----
style_node("Security Notes", "#FDEDEC", "Security & Quality\n(plaintext credentials, hardcoded MySQL, crash log)")
style_node("Design Patterns", "#E8DAEF", "Patterns\n(MVC, Lifecycle Listeners, Service Locator, RPC, SPI)")

for proj in ["BookSys", "Online", "Servlet_Test", "Session_T", "Crawler",
             "Email_Mass", "RobotChat", "webserviceTest", "shiroweb",
             "adaptive-loadbalance", "WorkTools", "trans_pro", "badGenius"]:
    dot.edge(proj, "Design Patterns", style="dashed", color="#808080", arrowhead="none")
    dot.edge(proj, "Security Notes", style="dotted", color="#C0392B", arrowhead="none")

# ---- Render ----
dot.render()
print("Rendered: leekoko_Java-Web_Architecture.png")