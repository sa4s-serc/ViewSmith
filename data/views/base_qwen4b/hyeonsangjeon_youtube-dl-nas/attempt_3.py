from diagrams import Cls, Box, Node, NodeStyle
from diagrams.programming.framework import Flask
from diagrams.programming.framework import Python
from diagrams.onprem.container import Docker
from diagrams.programming.network import WebSocket
from diagrams.programming.network import Rest
from diagrams.programming.network import Http
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Bash
from diagrams.onprem.storage import BlockStorage
from diagrams.onprem.network import InternalNetwork
from diagrams.onprem.network import Firewall

# Define architectural views and categories
class YoutubeDLNasView(Cls):
    # External Client
    WebBrowser = Node("Web Browser (Client)", style="fill:#4a90e2")

    # Network Layer
    NASNetwork = Node("NAS Network", style="stroke:#333")

    # Docker Container
    DockerHost = Node("Docker Host (NAS)", style="fill:#8250df")
    DockerContainer = Node("Docker Container (youtube-dl-nas)", style="fill:#c850c0")

    # Internal Backend Components
    BottleServer = Node("Bottle/WSGI (Gevent)", style="fill:#c850c0")
    DownloadManager = Node("GlobalDownloadManager", style="fill:#c0c850")
    Scheduler = Node("upd_schedule.py (Scheduler)", style="fill:#ff9f1c")
    WorkerThread = Node("Worker Thread (yt-dlp)", style="fill:#ff5050")

    # Security & State Components
    AuthStore = Node("Auth.json (State)", style="fill:#333")
    HistoryStore = Node("download_history.json (History)", style="fill:#333")
    SecretManager = Node("Auth.json (Secrets)", style="fill:#333")
    TermsManager = Node("Auth.json (Terms)", style="fill:#333")

    # Frontend Components
    Frontend = Node("Frontend (HTML/JS)", style="fill:#50c878")
    WebSocketClient = Node("WebSocket Client", style="fill:#50c878")
    LocalStorage = Node("localStorage (Client Side)", style="fill:#ff9f1c")

    # Infrastructure & Tools
    FFmpeg = Node("FFmpeg (System)", style="fill:#50c878")
    DownloadVolume = Node("/downfolder (Volume)", style="stroke:#333")
    DownloadFolder = Node("Download Folder", style="stroke:#333")

    # Security Infrastructure
    Firewall = Node("Firewall", style="stroke:#333")

# Generate diagram
with YoutubeDLNasView("youtube-dl-nas Architecture"):
    # Network Layer
    NASNetwork << InternalNetwork
    Firewall << Firewall
    Firewall >> NASNetwork

    # Docker Host & Container
    DockerHost << Docker
    DockerHost >> DockerContainer
    DockerContainer << DockerContainer

    # Internal Backend Components
    DockerContainer >> BottleServer
    DockerContainer >> DownloadManager
    DockerContainer >> Scheduler

    # Scheduler -> Worker
    Scheduler >> WorkerThread
    WorkerThread << WorkerThread

    # Security & State Management
    DockerContainer >> AuthStore
    DockerContainer >> HistoryStore
    DockerContainer >> SecretManager
    DockerContainer >> TermsManager
    AuthStore << AuthStore
    HistoryStore << HistoryStore
    SecretManager << SecretManager
    TermsManager << TermsManager

    # Frontend & Client Interaction
    WebBrowser >> WebSocketClient
    WebBrowser >> Frontend
    WebBrowser >> LocalStorage

    # WebSocket & REST Communication
    Frontend >> WebSocketClient
    WebSocketClient << WebSocket
    WebSocketClient >> BottleServer
    BottleServer << WebSocketHandler

    Frontend >> Rest
    Rest << REST_API
    Rest >> BottleServer
    BottleServer << REST_API_Endpoint

    # Infrastructure & Tools
    DownloadManager >> WorkerThread
    WorkerThread >> FFmpeg
    WorkerThread << WorkerThread_yt_dlp

    WorkerThread >> DownloadVolume
    DownloadVolume << Volume
    DownloadVolume >> DownloadFolder
    DownloadFolder << Download_Folder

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