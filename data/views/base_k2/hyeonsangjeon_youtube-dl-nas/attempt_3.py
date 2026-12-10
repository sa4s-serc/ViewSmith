import diagrams

from diagrams import Diagram, Edge
from diagrams.programming.framework import Flask
from diagrams.programming.language import Python
from diagrams.onprem.compute import Server
from diagrams.onprem.container import Docker
from diagrams.onprem.database import PostgreSQL
from diagrams.generic.network import Client
from diagrams.generic.device import Device
from diagrams.generic.network import Internet
from diagrams.onprem.messaging import Kafka
from diagrams.onprem.messaging import RabbitMQ
from diagrams.onprem.analytics import Hadoop
from diagrams.onprem.analytics import Kafka
from diagrams.onprem.container import Docker
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import HAProxy
from diagrams.saas.storage import NAS
from diagrams.azure.compute import VM
from diagrams.azure.network import Internet as AzureInternet
from diagrams.azure.storage import StorageAccounts
from diagrams.azure.network import LoadBalancers
from diagrams.azure.identity import ActiveDirectory
from diagrams.azure.web import APIManagement
from diagrams.azure.integration import LogicApps
from diagrams.azure.identity import ManagedIdentities
from diagrams.azure.identity import KeyVaults
from diagrams.azure.database import CosmosDb
from diagrams.azure.storage import BlobStorage
from diagrams.azure.compute import AKS
from diagrams.azure.compute import ContainerApps
from diagrams.azure.network import ApplicationGateway
from diagrams.azure.monitor import Monitor
from diagrams.azure.devops import Boards
from diagrams.azure.devops import Repos
from diagrams.azure.devops import Pipelines
from diagrams.azure.integration import ServiceBus
from diagrams.azure.ai import ComputerVision
from diagrams.azure.ai import CustomVision
from diagrams.azure.ai import Face
from diagrams.azure.ai import TextAnalytics
from diagrams.azure.ai import VideoIndexer
from diagrams.azure.iot import IoT Hub
from diagrams.azure.iot import TimeSeriesInsights
from diagrams.azure.iot import DeviceManagement
from diagrams.azure.iot import DigitalTwins
from diagrams.azure.iot import IoT Central
from diagrams.azure.iot import IoT Operations
from diagrams.azure.iot import IoT Edge
from diagrams.azure.iot import IoT Hub Device Provisioning Service
from diagrams.azure.iot import IoT Solution Accelerators
from diagrams.azure.iot import Event Grid
from diagrams.azure.iot import Event Hubs
from diagrams.azure.iot import Stream Analytics
from diagrams.azure.ai import Anomaly Detector
from diagrams.azure.ai import Content Moderator
from diagrams.azure.ai import Custom Search
from diagrams.azure.ai importQnAMaker
from diagrams.azure.ai import Personalizer
from diagrams.azure.ai import Search
from diagrams.azure.ai import Recommendation
from diagrams.azure.ai import Language
from diagrams.azure.ai import Speech
from diagrams.azure.ai import Vision
from diagrams.azure.ai import Video
from diagrams.azure.ai import Face
from diagrams.azure.ai import Text Analytics
from diagrams.azure.ai import Anomaly Detector
from diagrams.azure.ai import Anomaly Detection
from diagrams.azure.ai import Video Indexer
from diagrams.azure.ai import Project Bot
from diagrams.azure.ai import Cognitive Services
from diagrams.azure.ai import Speech Service
from diagrams.azure.ai import Bing Search
from diagrams.azure.ai import Bing Speech
from diagrams.azure.ai import Bing Vision
from diagrams.azure.ai import Bing Custom Search
from diagrams.azure.ai import Bing Translator
from diagrams.azure.ai import Bing QnA Maker
from diagrams.azure.ai import Bing Video Indexer
from diagrams.azure.ai import Bing Anomaly Detector
from diagrams.azure.ai import Bing Content Moderator
from diagrams.azure.ai import Bing Custom Vision
from diagrams.azure.ai import Azure Search
from diagrams.azure.ai import Azure Bot Service
from diagrams.azure.ai import Azure Text Analytics
from diagrams.azure.ai import Azure Face API
from diagrams.azure.ai import Azure Video Indexer
from diagrams.azure.ai import Azure Anomaly Detector
from diagrams.azure.ai import Azure Content Moderator
from diagrams.azure.ai import Azure Cognitive Search
from diagrams.azure.ai import Azure QnA Maker
from diagrams.azure.ai import Azure Translator
from diagrams.azure.ai import Azure Speech Service
from diagrams.azure.ai import Azure Computer Vision
from diagrams.azure.ai import Azure Video Analyzer
from diagrams.azure.ai import Azure Language Understanding
from diagrams.azure.ai import Azure Knowledge Mining
from diagrams.azure.ai import Azure Personalizer
from diagrams.azure.ai import Azure Custom Vision
from diagrams.azure.ai import Azure Anomaly Detector
from diagrams.azure.ai import Azure Content Safety
from diagrams.azure.ai import Azure Form Recognizer
from diagrams.azure.ai import Azure Text Analytics
from diagrams.azure.ai import Azure Speech
from diagrams.azure.ai import Azure Vision
from diagrams.azure.ai import Azure Video
from diagrams.azure.ai import Azure Language
from diagrams.azure.ai import Azure Search
from diagrams.azure.ai import Azure Bot
from diagrams.azure.ai import Bing Translator
from diagrams.azure.ai import Bing Speech
from diagrams.azure.ai import Bing Vision
from diagrams.azure.ai import Bing QnA Maker
from diagrams.azure.ai import Bing Video Indexer
from diagrams.azure.ai import Bing Anomaly Detector
from diagrams.azure.ai import Bing Content Moderator
from diagrams.azure.ai import Bing Custom Search
from diagrams.azure.ai import Bing Custom Vision
from diagrams.azure.ai import Bing Computer Vision
from diagrams.azure.ai import Bing Text Analytics
from diagrams.azure.ai import Bing Language Understanding
from diagrams.azure.ai import Bing Form Recognizer
from diagrams.azure.ai import Bing Personalizer
from diagrams.azure.ai import Bing Knowledge Mining
from diagrams.azure.ai import Bing Custom Vision Training
from diagrams.azure.ai import Azure Active Directory
from diagrams.azure.ai import Azure Active Directory Authentication
from diagrams.azure.ai import Azure AD B2C
from diagrams.azure.ai import Azure AD Identity Protection
from diagrams.azure.ai import Azure AD Privileged Identity Management
from diagrams.azure.ai import Azure AD Domain Services
from diagrams.azure.ai import Azure AD Application Proxy
from diagrams.azure.ai import Azure AD Seamless Single Sign-On
from diagrams.azure.ai import Azure AD Conditional Access
from diagrams.azure.ai import Azure AD Identity Protection
from diagrams.azure.ai import Azure AD Privileged Identity Management
from diagrams.azure.ai import Azure AD Domain Services
from diagrams.azure.ai import Azure AD Application Proxy
from diagrams.azure.ai import Azure AD Seamless Single Sign-On
from diagrams.azure.ai import Azure AD Conditional Access
from diagrams.azure.ai import Azure AD Identity Protection
from diagrams.azure.ai import Azure AD Privileged Identity Management
from diagrams.azure.ai import Azure AD Domain Services
from diagrams.azure.ai import Azure AD Application Proxy
from diagrams.azure.ai import Azure AD Seamless Single Sign-On
from diagrams.azure.ai import Azure AD Conditional Access
from diagrams.azure.ai import Azure AD Identity Protection
from diagrams.azure.ai import Azure AD Privileged Identity Management
from diagrams.azure.ai import Azure AD Domain Services
from diagrams.azure.ai import Azure AD Application Proxy
from diagrams.azure.ai import Azure AD Seamless Single Sign-On
from diagrams.azure.ai import Azure AD Conditional Access
from diagrams.azure.ai import Azure AD Identity Protection

# Client-Server Architecture View for youtube-dl-nas

graph = Diagram(
    "youtube-dl-nas Client-Server & Docker Architecture",
    filename="youtube-dl-nas-architecture",
    outformat="png",
)

# --- Client / User layer ---
browser = Client(
    "Browser\n(jQuery + Bootstrap 3.5)",
    label="Web UI\nlogin, terms, downloads\nlocalStorage state",
)

internet = Internet("Internet")

# --- Deployment / Container layer ---
docker = Docker(
    "Docker Container\npython:3.10-slim\nffmpeg, v4l-utils, dos2unix",
    label="NAS / Docker host",
)

# --- Server layer ---
flask_server = Server(
    "Flask Server\nyoutube-dl-server.py",
    label="Backend API + WebSocket\nbottle_websocket / gevent-websocket",
)

# --- Download engine ---
yt_dlp = Server(
    "Download Engine\nyt-dlp CLI",
    label="Queue-based worker\nsingle-threaded\nbest/1440p/1080p/720p/480p\naudio mp3/m4a, SRT/VTT",
)

# --- Storage / persistence ---
history_db = PostgreSQL(
    "Download History\nmetadata/download_history.json\n(max 100, UUID entries)",
    label="Server-side persistence",
)

config = Server(
    "Configuration\nAuth.json",
    label="credentials, proxy, port, secret key",
)

nas = NAS("NAS Storage\ndownfolder")

# --- Scheduler ---
scheduler = Docker(
    "Scheduler\nAPScheduler\nhourly yt-dlp upgrade",
)

# --- WebSocket / real-time ---
websocket = Docker(
    "WebSocket\nbottle_websocket\nobserver pattern",
)

# Web UI interactions
browser >> Edge(
    internet,
    label="HTTPS / WebSocket\n[REQUEST_HISTORY]\n[RESTORE_HISTORY]\n[MSG] commands",
    color="#2E86C1",
)

browser << Edge(
    flask_server,
    label="download requests\n[COMPLETE] [PROGRESS]\n[TITLE] [CHANNEL] [THUMBNAIL]",
    color="#C0392B",
)

# Server internals
flask_server >> websocket("real-time broadcasts\nto connected clients")
flask_server >> yt_dlp("construct yt-dlp commands\n(format, quality, subtitles)")
flask_server << yt_dlp("download progress / results")
flask_server >> history_db("persist download metadata\n(latest prepended)")
flask_server >> config("read Auth.json\n(session signing, proxy)")
flask_server >> Edge(docker, label="runs inside", color="#7F8C8D")

# Download engine -> NAS storage
yt_dlp >> Edge(nas, label="save files\nmerged to MP4", color="#27AE60")

# Scheduler
scheduler >> Edge(yt_dlp, label="upgrade yt-dlp\n(hourly)", color="#8E44AD")

# WebSocket reconnection backoff annotation
websocket.note("reconnect: exponential backoff\n1s -> max 10s, 5 attempts")

flask_server.note("singleton download manager\n(thread-safe queue, shared client list)")

# Deployment note
docker.note("single container deployable\npython:3.10-slim base")

# Render
graph.render()