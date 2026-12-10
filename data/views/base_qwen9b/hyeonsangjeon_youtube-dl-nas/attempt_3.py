from diagrams import Diagram, Cluster
from diagrams.programming.language import Python
from diagrams.programming.framework import Flask
from diagrams.onprem.web import Nginx
from diagrams.generic import User, Cloud
from diagrams.onprem.network import Firewall
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import Queue
from diagrams.onprem.storage import NAS
from diagrams.onprem.iac import Docker
from diagrams.generic import Processor
from diagrams.onprem.network import WebServer

with Diagram("YouTube-DL-NAS Architecture", show=False, direction="TB", scale=1.5):
    
    # Client Layer
    with Cluster("Client Layer"):
        User("NAS User Browser") &~ Nginx("Web UI / Static Assets (React/JS)")
    
    # Edge Infrastructure & Security
    with Cluster("Edge & Security Gate"):
        Firewall("Auth.json / Session Check")
        Firewall("Path Sanitization")
        Firewall("Dynamic Secrets")
        Nginx("Reverse Proxy / WS Gateway")
    
    # Application Logic
    with Cluster("Application Layer"):
        Flask("Bottle Backend Server")
        Processor("GlobalDownloadManager (Singleton)")
        Queue("Download Task Queue")
        
        with Cluster("Real-Time Communication"):
            Processor("WebSocket Handler")
            Processor("Gevent Event Loop")
    
    # Execution Engine
    with Cluster("Download Execution Engine"):
        Processor("Gevent Worker Pool")
        Python("yt-dlp Subprocess (FFmpeg)")
        NAS("Download Storage / Files")
        PostgreSQL("History Log / Metadata")
    
    # Deployment Infrastructure
    with Cluster("Containerized Infrastructure"):
        Docker("Docker Container")
        WebServer("Host Network")

    # Data Flow & Logic
    User("NAS User Browser") >> Nginx("Web UI / Static Assets (React/JS)")
    Nginx("Reverse Proxy / WS Gateway") <<> User("NAS User Browser")
    
    Nginx("Reverse Proxy / WS Gateway") >> Firewall("Auth.json / Session Check")
    Firewall("Auth.json / Session Check") >> Flask("Bottle Backend Server")
    Firewall("Path Sanitization") >> Flask("Bottle Backend Server")
    
    Flask("Bottle Backend Server") >> Queue("Download Task Queue")
    Flask("Bottle Backend Server") >> Processor("GlobalDownloadManager (Singleton)")
    
    Queue("Download Task Queue") >> Processor("Gevent Worker Pool")
    Processor("Gevent Worker Pool") >> Python("yt-dlp Subprocess (FFmpeg)")
    Processor("Gevent Worker Pool") >> Processor("WebSocket Handler")
    
    Python("yt-dlp Subprocess (FFmpeg)") >> NAS("Download Storage / Files")
    Python("yt-dlp Subprocess (FFmpeg)") >> PostgreSQL("History Log / Metadata")
    Processor("WebSocket Handler") <<> User("NAS User Browser")
    
    Docker("Docker Container") >> Flask("Bottle Backend Server")
    Docker("Docker Container") >> NAS("Download Storage / Files")
    Docker("Docker Container") >> PostgreSQL("History Log / Metadata")
    
    Flask("Bottle Backend Server") <<> Processor("Gevent Event Loop")
    Flask("Bottle Backend Server") <<> Processor("WebSocket Handler")