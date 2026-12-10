from diagrams import Container, Entity, Domain, Cloud, Application, Edge
from diagrams.onprem.web import Nginx, NodeJS
from diagrams.onprem.database import MariaDB
from diagrams.onprem.storage import S3
from diagrams.onprem.databases import MariaDB
from diagrams.generic.web import AFrame, React
from diagrams.programming.language import Python

# Define Domains for the Client-Server Architecture
Domain.Client = Domain("Client-Side", "VR Experience & UI")
Domain.Server = Domain("Server-Side", "API & Logic")
Domain.Data = Domain("Data & Storage", "Persistence & Assets")

# --- Client Domain ---
# Core VR Rendering Layer
App.AFrame = Application("A-Frame Engine", "3D Rendering & Spatial Logic")
App.ReactOverlay = Application("React Components", "UI Overlays & State Management")
App.Annyang = Application("Annyang Library", "Voice Recognition")

# Specific Scene Components
Comp.SceneManager = Application("SceneManager", "Handles Scene Transitions & Navigation")
Comp.SpatialLayer = Application("SpatialLayer", "Manages x,y,z Coordinate Anchoring")
Comp.WikiTrigger = Application("WikiTrigger", "Handles Hotspot Interactions")

# --- Server Domain ---
# Backend Entry Point
App.ExpressServer = Application("Express API", "RESTful API Routes & Middleware")
App.AuthMiddleware = Application("AuthMiddleware", "Session & Bcrypt Authentication")

# Logic Controllers
Comp.PhotoController = Application("PhotoController", "CRUD for 360 Images")
Comp.CommentController = Application("CommentController", "Spatial Comment Logic")
Comp.WikiService = Application("WikiService", "Wikipedia API Integration")
Comp.S3Handler = Application("S3Handler", "AWS S3 Upload/Download")

# --- Data Domain ---
# Relational Data
Data.MariaDB = Entity("MariaDB", "Relational Storage (Sequelize ORM)")
Data.Users = Entity("Users", "User Profiles & Auth Data")
Data.Photos = Entity("Photos", "Metadata for 360 Images")
Data.Comments = Entity("Comments", "Spatially Anchored Text/Voice Data")
Data.Bookmarks = Entity("Bookmarks", "User Bookmarks")

# Object Storage
Data.S3Bucket = Entity("AWS S3 (vrpics)", "360 Image Storage")
Data.SharpGen = Entity("Sharp Library", "Server-side Thumbnail Generation")

# --- Build & Workflow ---
Build.Webpack = Application("Webpack", "ES6 Bundle & Optimization")

# --- Diagram Construction ---

with Container("Immerse VR Architecture"):
    
    # Client Stack
    with Domain.Client:
        AFrame
        ReactOverlay
        Annayang
        SceneManager
        SpatialLayer
        WikiTrigger
        
        # Internal Client Flow
        SceneManager >> Edge(label="Manages State") >> ReactOverlay
        SpatialLayer >> Edge(label="Anchors x,y,z") >> ReactOverlay
        Annayang >> Edge(label="Voice Input") >> SpatialLayer

    # Server Stack
    with Domain.Server:
        ExpressServer
        AuthMiddleware
        PhotoController
        CommentController
        WikiService
        S3Handler

        # Internal Server Flow
        ExpressServer >> Edge(label="Routes Request") >> AuthMiddleware
        AuthMiddleware >> Edge(label="Validates Token") >> (PhotoController, CommentController, WikiService)
        WikiService >> Edge(label="Fetches") >> Edge(label="External REST API")
        PhotoController >> Edge(label="Generates Thumb") >> SharpGen
        CommentController >> Edge(label="Stores Geo-data") >> MariaDB

    # Data Stack
    with Domain.Data:
        MariaDB
        S3Bucket
        SharpGen

        # Data Links
        MariaDB >> Edge(label="Sequelize ORM") >> (PhotoController, CommentController)
        S3Bucket >> Edge(label="Multipart Upload") >> S3Handler
        SharpGen >> Edge(label="Resized Image") >> S3Bucket

    # Communication Links (Client-Server)
    # React/A-Frame sends requests via HTTP/JSON to Express
    (ReactOverlay, AFrame) >> Edge(label="JSON API (REST)") >> ExpressServer
    ExpressServer >> Edge(label="JSON Response") >> (ReactOverlay, AFrame)

    # Asset Loading
    AFrame >> Edge(label="Loads Assets") >> S3Bucket
    AFrame >> Edge(label="Loads Wiki Data") >> WikiService

    # Build Pipeline
    Build.Webpack >> Edge(label="Compiles ES6") >> (AFrame, ReactOverlay)