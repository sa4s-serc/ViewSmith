from diagrams import Clusters, Cloud, Database, Server, Shape
from diagrams.oci import OCI
from diagrams.programming import Language, Framework, FrameworkClass, LanguageClass
from diagrams.onprem import VCS, CI/CD, Queue, Container, Workflow
from diagrams.onprem import Git
from diagrams.elastic import Elasticsearch
from diagrams.aws import S3, EC2
import diagrams.aws as aws
import diagrams.onprem as onprem
import diagrams.programming as prog
import diagrams.oci as oci

# Define custom styles for clarity
style = {
    "node": {
        "fillcolor": "#e0e0e0",
        "strokecolor": "#000000",
        "shape": "box",
        "fontname": "Arial",
        "fontsize": 12,
        "style": "rounded",
        "width": 2,
        "height": 1.5
    },
    "edge": {
        "color": "#333333",
        "arrowhead": "normal",
        "arrowtail": "normal",
        "fontsize": 11
    }
}

# Architecture: nforge_devnote (N4Wiki)
# View: Distributed Document Writing Environment with Git-as-Database

# 1. External Clients (Browsers)
client = Shape("N4Wiki Client", shape="ellipse", style=style["node"])

# 2. Frontend Layer (Browser/Node.js)
frontend_cluster = Clusters("Frontend Layer", style=style["node"])
frontend_cluster += Shape("CodeMirror 2 Editor", style=style["node"])
frontend_cluster += Shape("Socket.io Client", style=style["node"])
frontend_cluster += Shape("i18n Module (en/ko)", style=style["node"])
frontend_cluster += Shape("Custom Logic (jQuery/Underscore)", style=style["node"])

# 3. Backend Logic (Node.js / CoffeeScript)
backend_cluster = Clusters("Backend Logic (Node.js)", style=style["node"])
backend_cluster += Shape("app.coffee (Main Entry)", style=style["node"])
backend_cluster += Shape("wikiApp.coffee (CRUD)", style=style["node"])
backend_cluster += Shape("userApp.coffee (Auth)", style=style["node"])
backend_cluster += Shape("fileApp.coffee (File Upload)", style=style["node"])
backend_cluster += Shape("adminApp.coffee (Admin)", style=style["node"])

# 4. Core Library Layer (GitFS Abstraction)
lib_cluster = Clusters("Core Libraries (lib/)", style=style["node"])
lib_cluster += Shape("gitfs.js (Core Engine)", style=style["node"], fillcolor="#c0c0c0") # Highlight core
lib_cluster += Shape("wiki.js (High-level API)", style=style["node"])
lib_cluster += Shape("graph.js (Traversal)", style=style["node"])
lib_cluster += Shape("renderer.js (Markdown)", style=style["node"])
lib_cluster += Shape("mailer.js (Notifications)", style=style["node"])
lib_cluster += Shape("config.js (Config)", style=style["node"])

# 5. Git Repository (Data Store)
git_repo = Shape("Git Repository (objects/refs/)", style=style["node"], fillcolor="#87CEEB") # Highlight storage

# 6. Infrastructure/Services
infra_cluster = Clusters("Infrastructure & Services", style=style["node"])
infra_cluster += Shape("Nginx (Proxy)", style=style["node"])
infra_cluster += Shape("Travis CI (CI/CD)", style=style["node"])
infra_cluster += Shape("Mailer Service", style=style["node"])

# Add Library Nodes to the diagram
lib_cluster += CodeMirror2()
lib_cluster += SocketIo()
lib_cluster += i18n()
lib_cluster += CustomLogic()

# Add Backend Nodes
backend_cluster += App()
backend_cluster += WikiApp()
backend_cluster += UserApp()
backend_cluster += FileApp()
backend_cluster += AdminApp()

# Add Core Library Nodes
lib_cluster += GitFs()
lib_cluster += WikiLib()
lib_cluster += GraphLib()
lib_cluster += RendererLib()
lib_cluster += MailerLib()
lib_cluster += ConfigLib()

# Add Infrastructure Nodes
infra_cluster += Nginx()
infra_cluster += TravisCI()
infra_cluster += MailerService()

# Draw Connections
# Client to Frontend
client >> frontend_cluster

# Client to Backend (via Frontend logic)
frontend_cluster >> backend_cluster

# Backend to Core Library
backend_cluster >> lib_cluster

# Core Library to Git Repository
lib_cluster >> git_repo

# Backend to Infrastructure
backend_cluster >> infra_cluster

# Render the diagram
git = Shape("N4Wiki GitFS Abstraction", style=style["node"], fillcolor="#d8bfd8")
git >> git_repo

# Final Diagram Construction
main_diagram = Shape("N4Wiki Architecture", style=style["node"])
main_diagram += client
main_diagram += frontend_cluster
main_diagram += backend_cluster
main_diagram += lib_cluster
main_diagram += git_repo
main_diagram += infra_cluster

# Render
main_diagram.render("nforge_devnote_architecture.png")