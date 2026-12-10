from diagrams import Cls, Box, Node
from diagrams.programming.framework import Bottle
from diagrams.programming.framework import Python
from diagrams.onprem.container import Docker
from diagrams.onprem.queue import Celery
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.network import WebSocket
from diagrams.programming.network import Rest
from diagrams.programming.network import Http
from diagrams.programming.language import Javascript
from diagrams.programming.language import Bash
from diagrams.onprem.storage import BlockStorage
from diagrams.onprem.network import InternalNetwork
from diagrams.onprem.network import Firewall

# Define architectural views and categories
class ArchitectureView(Cls):
    # External Client
    WebBrowser = "Web Browser (Client)"

    # Network Layer
    NASNetwork = "NAS Network"

    # Docker Container
    DockerHost = "Docker Host (NAS)"
    DockerContainer = "Docker Container (youtube-dl-nas)"

    # Internal Backend Components
    BottleServer = "Bottle/WSGI (Gevent)"
    DownloadManager = "GlobalDownloadManager"
    Scheduler = "upd_schedule.py (Scheduler)"
    WorkerThread = "Worker Thread (yt-dlp)"

    # Security & State Components
    AuthStore = "Auth.json (State)"
    HistoryStore = "download_history.json (History)"
    SecretManager = "Auth.json (Secrets)"
    TermsManager = "Auth.json (Terms)"

    # Frontend Components
    Frontend = "Frontend (HTML/JS)"
    WebSocketClient = "WebSocket Client"
    LocalStorage = "localStorage (Client Side)"

    # Infrastructure & Tools
    FFmpeg = "FFmpeg (System)"
    DownloadVolume = "/downfolder (Volume)"
    DownloadFolder = "Download Folder"

    # Security Infrastructure
    Firewall = "Firewall"

# Generate diagram
with ArchitectureView("youtube-dl-nas Architecture"):
    # Network Layer
    NASNetwork << "Internal Network"
    Firewall << "Firewall"
    Firewall >> NASNetwork

    # Docker Host & Container
    DockerHost << "Docker Host"
    DockerHost >> DockerContainer
    DockerContainer << "Docker Container"

    # Internal Backend Components
    DockerContainer >> BottleServer
    DockerContainer >> DownloadManager
    DockerContainer >> Scheduler

    # Scheduler -> Worker
    Scheduler >> WorkerThread
    WorkerThread << "Worker Thread"

    # Security & State Management
    DockerContainer >> AuthStore
    DockerContainer >> HistoryStore
    DockerContainer >> SecretManager
    DockerContainer >> TermsManager
    AuthStore << "Auth.json"
    HistoryStore << "download_history.json"
    SecretManager << "Secrets"
    TermsManager << "Terms"

    # Frontend & Client Interaction
    WebBrowser >> WebSocketClient
    WebBrowser >> Frontend
    WebBrowser >> LocalStorage

    # WebSocket & REST Communication
    Frontend >> WebSocketClient
    WebSocketClient << "WebSocket"
    WebSocketClient >> BottleServer
    BottleServer << "WebSocket Handler"

    Frontend >> Rest
    Rest << "REST API"
    Rest >> BottleServer
    BottleServer << "REST API Endpoint"

    # Infrastructure & Tools
    DownloadManager >> WorkerThread
    WorkerThread >> FFmpeg
    WorkerThread << "yt-dlp"

    WorkerThread >> DownloadVolume
    DownloadVolume << "Volume"
    DownloadVolume >> DownloadFolder
    DownloadFolder << "Download Folder"

    # Styling
    WebBrowser.style = "fill:#4a90e2"
    Frontend.style = "fill:#50c878"
    LocalStorage.style = "fill:#ff9f1c"
    WebSocketClient.style = "fill:#50c878"
    DockerHost.style = "fill:#8250df"
    DockerContainer.style = "fill:#c850c0"
    BottleServer.style = "fill:#c850c0"
    DownloadManager.style = "fill:#c0c850"
    Scheduler.style = "fill:#ff9f1c"
    WorkerThread.style = "fill:#ff5050"
    FFmpeg.style = "fill:#50c878"
    AuthStore.style = "fill:#333"
    HistoryStore.style = "fill:#333"
    SecretManager.style = "fill:#333"
    TermsManager.style = "fill:#333"
    NASNetwork.style = "stroke:#333"
    DownloadVolume.style = "stroke:#333"
    DownloadFolder.style = "stroke:#333"
    Firewall.style = "stroke:#333"

    # Labels
    WebSocketClient.node.label = "Push Updates"
    Rest.node.label = "REST API"
    BottleServer.node.label = "Async Server"
    WorkerThread.node.label = "Async Worker"
    AuthStore.node.label = "Auth/Auth.json"
    HistoryStore.node.label = "History JSON"
    FFmpeg.node.label = "FFmpeg"
    DownloadVolume.node.label = "Volume"