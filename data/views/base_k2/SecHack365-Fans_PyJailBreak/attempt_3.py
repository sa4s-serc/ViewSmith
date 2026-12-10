


# PyJailBreak Architecture Diagram

```python
from diagrams import Diagram, Edge
from diagrams.onprem.client import User
from diagrams.onprem.network import Nginx, Internet
from diagrams.onprem.compute import Server
from diagrams.generic.blank import Blank


with Diagram("PyJailBreak Architecture", direction="LR", filename="pyjailbreak_arch", show=False):
    # Actor / Client
    user = User("User / Attacker")

    # Frontend
    frontend = Server(
        "Next.js UI\n(React, MUI, Redux Toolkit, Zod)\ncomponents: RequestForm, ExecuteAttack, DialogEditor, payloads",
        label="Frontend\nNext.js 13 + React",
    )

    # Backend
    nginx = Nginx("nginx\n(proxy)")
    backend = Server(
        "Flask API Server\napi/app.py\n/scan endpoint\nuWSGI :23141\nprivilege_mode=False",
        label="Backend\nFlask + uWSGI",
    )

    # Backend internal modules (subcomponents inside backend)
    with backend:
        http_mod = Server(
            "http_attack()\nGET/POST/HTTPS\npayload dispatch",
            label="HTTP transport",
        )
        socket_mod = Server(
            "socket_attack()\nraw socket connections",
            label="Raw socket transport",
        )
        validation = Server(
            "Response validation\nplain / eval / regex\nseverity: safe, warning, critical, unknown",
            label="Validation & Severity",
        )

    # Vulnerable target services
    vuln1 = Server("example_01:4441", label="eval() calculator (denylist)")
    vuln2 = Server("example_02:4442", label="ASCII denylist calculator")
    vuln3 = Server("example_03:4443", label="unrestricted eval (IMCTF printtext)")
    vuln4 = Server("example_04:4444", label="eval(f'{x} * {v}') (SECCON hitchhike)")
    vuln5 = Server("example_05:4445", label="Flask SSTI (render_template_string)")

    # Payload library
    payloads = Server(
        "17 Python RCE payloads\n__import__('os').system(...)\nexec() obfuscation\nFlask template injection\nSSTI",
        label="Payload Library\n(payloads.ts)",
    )

    # External default endpoint
    public_host = Internet("fans.sechack365.com:8080\n(default hosted instance)")

    # Emulated/mock mode
    mock = Blank("Emulated / Mock mode\n(random severities, no server contact)")

    # Relationships
    user >> frontend

    frontend >> nginx >> backend

    payloads >> frontend  # payload library loaded into the frontend UI
    payloads >> backend   # payloads dispatched by the API

    # Backend dispatch to transports (adapter pattern)
    backend >> http_mod
    backend >> socket_mod

    # Transports target vulnerable services
    for target in (vuln1, vuln2, vuln3, vuln4, vuln5):
        http_mod >> target
        socket_mod >> target

    # Validation flow
    http_mod >> validation
    socket_mod >> validation
    validation >> backend

    # Mock mode bypass
    payloads >> mock
    mock >> backend

    # External hosted default endpoint
    backend >> public_host

    # Emulated/mock mode bypasses external endpoint
    mock >> public_host
```