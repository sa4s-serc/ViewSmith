from diagrams import Cls, Box, Node
from diagrams.aws.general import Client
from diagrams.programming.framework import Bottle
from diagrams.programming.framework import Python
from diagrams.onprem.container import Docker
from diagrams.onprem.container import Gunicorn
from diagrams.onprem.queue import Celery
from diagrams.onprem.database import PostgreSQL
from diagrams.aws.security import IAM
from diagrams.programming.network import Rest
from diagrams.programming.network import WebSocket
from diagrams.programming.network import Http

# Define architectural views and categories
class ClientView(Cls):
    # Client & Browser
    Client = "Client"

    # Docker Container
    DockerContainer = "Docker"

    # Internal Components
    WebServer = "Bottle/WSGI (Gevent)"
    DownloadManager = "GlobalDownloadManager"
    Scheduler = "upd_schedule.py (Scheduler)"
    WorkerThread = "Worker Thread (yt-dlp)"
    AuthStore = "Auth.json (State)"
    HistoryStore = "download_history.json (History)"

    # Frontend
    Frontend = "Frontend (HTML/JS)"

    # Data Sources
    FFmpeg = "FFmpeg"
    DownloadVolume = "/downfolder (Volume)"

    # Security
    Security = "Security Layer (Auth/Session)"

# Generate diagram
with ClientView("youtube-dl-nas Architecture"):
    # Main Container
    DockerContainer << "Docker Container"

    # Web Server Layer (Main)
    WebServer >> "Bottle/WSGI (Gevent)"
    
    # Scheduler
    DockerContainer >> "upd_schedule.py (Scheduler)"
    Scheduler >> "Worker Thread (yt-dlp)"

    # Frontend Connection
    Client >> Frontend
    Frontend >> "WebSocket"
    Frontend << "WebSocket"
    Frontend >> "REST API"
    Frontend << "REST API"

    # Internal Logic Flows
    WebServer >> DownloadManager
    WebServer >> Scheduler
    DownloadManager >> WorkerThread
    WorkerThread >> FFmpeg
    WorkerThread >> DownloadVolume

    # Security & State Management
    WebServer >> Security
    DownloadManager >> Security
    AuthStore >> Security
    HistoryStore >> Security

    # Data Persistence
    DownloadManager >> HistoryStore
    HistoryStore >> Frontend
    AuthStore >> Frontend

    # Styling
    Client.style = "fill:#4a90e2"
    Frontend.style = "fill:#50c878"
    DockerContainer.style = "fill:#8250df"
    WebServer.style = "fill:#c850c0"
    WorkerThread.style = "fill:#c0c850"
    FFmpeg.style = "fill:#ff5050"
    Security.style = "stroke:#333"
    DownloadVolume.style = "stroke:#333"
    
    # Labels
    WebServer.node.label = "Async Server"
    WorkerThread.node.label = "Async Worker"
    FFmpeg.node.label = "FFmpeg"
    Security.node.label = "Auth/Auth.json"