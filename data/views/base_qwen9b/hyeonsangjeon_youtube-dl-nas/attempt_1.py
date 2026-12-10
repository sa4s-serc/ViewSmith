from diagrams import Diagram, Cluster
from diagrams.programming.framework import Flask
from diagrams.onprem.web import Nginx
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.storage import NAS
from diagrams.onprem.network import Firewall
from diagrams.programming.language import Python
from diagrams.generic import Processor
from diagrams.onprem.iac import Docker
from diagrams.generic import User

with Diagram("YouTube-DL-NAS Architecture", show=False):
    with SubGraph("Client Side"):
        User("NAS User") >> Nginx("Web UI / Static Files")
        Nginx <<> Flask("Frontend Logic")
        Nginx >> Nginx("HTTPS/80")
        
    with SubGraph("Application Layer"):
        Flask("Frontend Logic") >> Firewall("Auth Filter") >> Nginx("Bottle Web Server")
        
        with Cluster("Backend Core"):
            Nginx("Bottle Web Server") >> Python("GlobalDownloadManager")
            Nginx <<> Nginx("WebSocket / Events")
            Python("GlobalDownloadManager") >> Processor("Gevent Thread Pool")
            
        with Cluster("Download Worker"):
            Processor("Gevent Thread Pool") >> Nginx("yt-dlp Subprocess")
            Nginx("yt-dlp Subprocess") >> NAS("File Output")
            Nginx("yt-dlp Subprocess") >> PostgreSQL("History Log")
            
        with Cluster("Infrastructure"):
            Docker("Docker Container") >> Nginx("Bottle Web Server")
            Docker >> NAS("Volume Mount")
            Docker >> PostgreSQL("Volume Mount")
            
    with Cluster("Security & Config"):
        Firewall("Auth.json / Session Check")
        Firewall("Path Sanitization")
        Firewall("Dynamic Secrets")
        
    User("NAS User") >> Nginx("Web UI / Static Files")