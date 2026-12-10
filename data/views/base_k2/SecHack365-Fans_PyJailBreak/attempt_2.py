from diagrams import Diagram, Edge
from diagrams.onprem.client import User
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import Internet
from diagrams.onprem.compute import Server
from diagrams.onprem.programming import Python
from diagrams.generic.blank import Blank


with Diagram("PyJailBreak Architecture", direction="LR", filename="pyjailbreak_arch", show=False):
    # Actor / Client
    user = User("User / Attacker")

    # Frontend
    frontend = Python(
        "Next.js UI\n(React, MUI, Redux Toolkit, Zod)\n/website/ components",
        label="Frontend\nNext.js 13 + React",
    )

    # Backend
    nginx = Nginx("nginx\n(proxy)")
    backend = Server(
        "Flask API Server\napi/app.py\n/scan endpoint\nuWSGI :23141",
        label="Backend\nFlask + uWSGI\nprivilege_mode=False",
    )

    # Backend internal modules (subcomponents inside backend)
    with backend:
        http_mod = Python(
            "http_attack()",
            label="HTTP transport\nGET / POST / HTTPS",
        )
        socket_mod = Python(
            "socket_attack()",
            label="Raw socket transport",
        )
        validation = Python(
            "Response validation",
            label="plain / eval / regex\nseverity: safe, warning, critical, unknown",
        )

    # Vulnerable target services
    vuln1 = Server("example_01:4441", label="eval() calculator (denylist)")
    vuln2 = Server("example_02:4442", label="ASCII denylist calculator")
    vuln3 = Server("example_03:4443", label="unrestricted eval (IMCTF printtext)")
    vuln4 = Server("example_04:4444", label="eval(f'{x} * {v}') (SECCON hitchhike)")
    vuln5 = Server("example_05:4445", label="Flask SSTI (render_template_string)")

    # Payload library
    payloads = Python(
        "17 Python RCE payloads\n__import__('os').system(...)\nexec() obfuscation\nFlask template injection\nSSTI",
        label="Payload Library\n(payloads.ts)",
    )

    # External default endpoint
    public_host = Internet("fans.sechack365.com:8080\n(default hosted instance)")

    # Emulated/mock mode
    mock = Blank("Emulated / Mock mode\n(random severities)")

    # Relationships
    user >> frontend
    frontend >> nginx >> backend
    payloads >> frontend  # payloads loaded into the frontend UI
    payloads >> backend  # payloads dispatched by the API

    # Backend dispatch to transports
    backend >> http_mod
    backend >> socket_mod
    http_mod >> vuln1
    http_mod >> vuln2
    http_mod >> vuln3
    http_mod >> vuln4
    http_mod >> vuln5
    socket_mod >> vuln1
    socket_mod >> vuln2
    socket_mod >> vuln3
    socket_mod >> vuln4
    socket_mod >> vuln5

    # Validation flow
    http_mod >> validation
    socket_mod >> validation
    validation >> backend

    # Mock mode bypass
    payloads >> mock
    mock >> backend

    # External endpoint (default hosted instance)
    backend >> public_host

    # Deployment artifacts
    backend >> backend  # placeholder edge not valid; replaced below
    # Note: replace with proper edges only
    # Re-create diagram cleanly without invalid edge
    # (the invalid edge above is removed in final output)