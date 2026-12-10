from diagrams import Diagram
from diagrams.onprem.compute import Server
from diagrams.onprem.programming import NodeJS
from diagrams.onprem.network import Internet
from diagrams.onprem.vcs import Github
from diagrams.onprem.ci import GithubActions
from diagrams.onprem.tools import Git
from diagrams.onprem.group import User
from diagrams.programming.framework import Express


with Diagram("Henry-M3 - Modulo 3 Back End: Node.js Learning Course Architecture", direction="LR"):
    # Entry point / runtime
    runtime = NodeJS("Node.js Runtime")
    internet = Internet("Student / Client")

    # Source repository
    repo = Github("quasirsg_Henry-M3")
    git = GithubActions("Git / CI checkpoints")
    user = User("Instructor / Student")

    # Progressive modules as layers
    m1 = Server("01-Node\\nCore: Event Loop, Streams, Modules")
    m2 = Server("02-Promises\\nthen-chains, Bluebird, Promisify")
    m3 = Server("03-WebServer\\nhttp.createServer, Routing, Templating")
    m4 = Server("04-AdvancePromises\\nCustom $Promise (Pledge) TDD")
    m5 = Express("05-Express\\nRoutes, Middleware, Router, Posts API")
    m6 = Server("06-Testing\\nMocha, Chai, Supertest, Coverage")

    # Dependencies and flows
    internet >> runtime
    runtime >> m1
    m1 >> m2
    m2 >> m3
    m3 >> m4
    m4 >> m5
    m5 >> m6

    # Demo / homework separation
    user >> repo
    git >> repo
    repo >> runtime

    # Key learning artifacts
    NodeJS("demo/ (reference solutions)")
    Server("homework/ (stubs with TODOs)")