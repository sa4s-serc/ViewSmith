from diagrams import Cluster, Diagram, Edge
from diagrams.programming.language import JavaScript, CoffeeScript
from diagrams.onprem.vcs import Git
from diagrams.onprem.webserver import Node
from diagrams.onprem.client import Users
from diagrams.onprem.security import Firewall
from diagrams.onprem.messagebroker import SocketIO
from diagrams.onprem.database import CouchDB
from diagrams.onprem.queue import RabbitMQ
from diagrams.generic.network import LocalStorage
from diagrams.programming.framework import jQuery

with Diagram("nforge_devnote: Git-Backed Distributed Wiki", show=False, direction="TB"):
    with Cluster("Client Layer"):
        browser = Users("Client Browser")
        editor = jQuery("CodeMirror Editor")
        local_cache = LocalStorage("Drafts & State")

    with Cluster("Edge & Gateway"):
        wss = SocketIO("Socket.IO Gateway")
        firewall = Firewall("Security Filters")

    with Cluster("Application Layer"):
        app_logic = CoffeeScript("App Logic (CoffeeScript)")
        wiki_controller = JavaScript("Wiki Controller")
        renderer = JavaScript("Markdown Renderer")
        auth = JavaScript("Auth & Session Manager")
        watcher = JavaScript("File Watcher")

    with Cluster("Storage Engine (GitFS)")
        git_repo = Git("pages.git Repository")
        git_objects = Git("Git Objects (Blobs/Trees)")

    with Cluster("DevOps & Testing"):
        mocha = RabbitMQ("Mocha Test Suite")
        zombie = RabbitMQ("Zombie.js Browser Tests")
        linter = RabbitMQ("Custom JS Linter")

    # Connect Client to Edge
    browser >> wss
    local_cache >> app_logic

    # Connect Edge to App
    wss >> app_logic
    editor >> app_logic

    # Internal App Logic
    app_logic >> wiki_controller
    wiki_controller >> renderer
    auth >> wiki_controller
    watcher >> git_repo

    # App to Storage
    wiki_controller >> git_objects
    wiki_controller >> git_repo

    # DevOps & Quality
    mocha >> app_logic
    zombie >> browser
    linter >> app_logic

    # Styling
    with subgraph(""):
        git_objects = git_objects.fill("#9c27b0")
        git_repo = git_repo.fill("#9c27b0")
        wiki_controller = wiki_controller.fill("#2196f3")