import os
from diagrams import Diagram, EdgeParams

# NodeJS / Express runtime
try:
    from diagrams.programming.language import NodeJS
except Exception:
    from diagrams.programming.language import Node
    NodeJS = Node

# Simple server / module boxes
from diagrams.onprem.compute import Server

try:
    from diagrams.programming.framework import Express
except Exception:
    Express = Server

try:
    from diagrams.onprem.network import Internet
except Exception:
    Internet = Server

try:
    from diagrams.onprem.vcs import Github
except Exception:
    Github = Server

try:
    from diagrams.programming.flowchart import StartEnd
except Exception:
    StartEnd = Server

with Diagram(
    "Henry-M3 - Modulo 3 Back End: Node.js Learning Course Architecture",
    direction="LR",
    filename="engineering_view",
):
    # Entry point / runtime
    runtime = NodeJS("Node.js Runtime")
    internet = Internet("Student / Client")

    # Source repository
    repo = Github("quasirsg_Henry-M3")

    # Progressive modules as layers
    m1 = Server("01-Node\nCore: Event Loop, Streams, Modules")
    m2 = Server("02-Promises\nthen-chains, Bluebird, Promisify")
    m3 = Server("03-WebServer\nhttp.createServer, Routing, Templating")
    m4 = Server("04-AdvancePromises\nCustom $Promise (Pledge) TDD")
    m5 = Express("05-Express\nRoutes, Middleware, Router, Posts API")
    m6 = Server("06-Testing\nMocha, Chai, Supertest, Coverage")

    # Dependencies and flows
    internet >> runtime
    runtime >> m1
    m1 >> m2
    m2 >> m3
    m3 >> m4
    m4 >> m5
    m5 >> m6

    # Demo / homework separation
    repo >> runtime

    # Key learning artifacts
    demo = Server("demo/ (reference solutions)")
    homework = Server("homework/ (stubs with TODOs)")
    repo >> demo
    repo >> homework

    # Pedagogical scaffolding: demo feeds runtime, homework stubs await completion
    demo >> runtime
    homework >> runtime

    # Error-first callbacks (01-03) superseded by promises (02/04)
    m1 >> m2
    m2 >> m1  # pragmatic bidirectional: callback-to-promise progression

    # Custom promise library used by express and testing
    pledge = Server("04 pledge.js (stub)")
    m4 >> pledge
    pledge >> m5
    pledge >> m6

    # Final entry point
    start_end = StartEnd("Run /node app.js")
    runtime >> start_end

# Ensure output is created in current directory
os.makedirs(".", exist_ok=True)