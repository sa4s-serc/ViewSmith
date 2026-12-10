import diagrams

from diagrams.azure.network import Internet
from diagrams.generic.network import Client
from diagrams.generic.os import Debian
from diagrams.generic.device import Device
from diagrams.onprem.compute import Server
from diagrams.onprem.container import Docker
from diagrams.azure.compute import VM
from diagrams.onprem.database import PostgreSQL

from diagrams import Diagram, Edge

# Client-Server Architecture View for youtube-dl-nas

graph = Diagram(
    "youtube-dl-nas Architecture",
    filename="youtube-dl-nas-architecture",
    outformat="png",
)

# Client layer
client = Client(
    "Browser\n(jQuery + Bootstrap 3.5)",
    label="Web UI\nlogin, terms, downloads\nlocalStorage state",
)

# External network
internet = Internet("Internet")

# NAS device
nas = Device("NAS\n(Storage)")

# Deployment container
docker = Docker("Docker\npython:3.10-slim")

# Flask application server
flask_server = Server("Flask Server\nyoutube-dl-server.py")

# Download engine
yt_dlp = Debian("Download Engine\nyt-dlp CLI\nQueue-based processing")

# Download history storage
history_db = PostgreSQL("Download History\nmetadata/download_history.json")

# Config
config = Debian("Configuration\nAuth.json\n(credentials, proxy)")

# WebSocket notification flow
client >> Edge(internet, label="HTTPS / WebSocket\n[REQUEST_HISTORY]\n[COMPLETE] [PROGRESS]")

flask_server >> Docker("Docker Container")
flask_server >> yt_dlp("yt-dlp commands\n(format, quality, subtitles)")
flask_server >> history_db("persist download\nmetadata (UUID)")
flask_server >> config("read config\n(sessions, proxy)")
yt_dlp >> nas("download files")
flask_server >> Edge(internet, label="session cookies\nauthentication")

# Scheduler note
flask_server.note("APScheduler: hourly yt-dlp upgrade")

# Deployment style
docker.note("Docker container host")

graph.render()