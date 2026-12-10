from diagrams import Container, Domain, Entity, Application, Edge
from diagrams.onprem.web import Nginx
from diagrams.generic.web import React, AFrame
from diagrams.onprem.queue import MariaDB
from diagrams.onprem.storage import S3
from diagrams.programming.language import NodeJS
from diagrams.onprem.security import Bcrypt

# Define the main container for the system
with Container("Immerse VR Architecture"):

    # 1. Client Domain (Frontend)
    with Domain("Client - VR Experience", "React/A-Frame Rendering"):
        App.React = Application("React App", "UI Overlays, State, Auth")
        App.AFrame = Application("A-Frame Engine", "3D Canvas, Camera, Lighting")
        App.Annyang = Application("Annyang Lib", "Voice-to-Text Recognition")
        
        # Internal Client Flow
        App.Annyang >> Edge(label="Captures Input") >> App.React
        App.React >> Edge(label="Manages State") >> App.AFrame

    # 2. Server Domain (Backend API)
    with Domain("Server - Node.js Backend", "API Logic & Orchestration"):
        App.Express = Application("Express Server", "REST API Routes & Entry Point")
        App.Auth = Application("Auth Middleware", "Session & Bcrypt Validation")
        App.Controllers = Application("Controllers", "Photo, Comment, Wiki Logic")
        
        # Internal Server Flow
        App.Express >> Edge(label="Routes Requests") >> App.Auth
        App.Auth >> Edge(label="Validates User") >> App.Controllers
        App.Controllers >> Edge(label="Process Logic") >> App.Express

    # 3. Data & Storage Domain
    with Domain("Data & Storage", "Persistence & Assets"):
        DB.MariaDB = Entity("MariaDB", "Relational DB (Sequelize ORM)")
        Stor.S3 = Entity("AWS S3 (vrpics)", "360 Image Storage")
        Lib.Sharp = Entity("Sharp Library", "Thumbnail Generation")
        
        # Data Links
        DB.MariaDB >> Edge(label="Stores: Users, Photos, Comments") >> App.Controllers
        Stor.S3 >> Edge(label="Stores: Full 360 Images") >> App.Controllers
        Lib.Sharp >> Edge(label="Generates & Saves Thumbs") >> Stor.S3

    # 4. Build & Workflow
    Build.Webpack = Application("Webpack", "ES6 Bundling & Optimization")
    Build.Webpack >> Edge(label="Produces Bundle") >> App.React

    # 5. External Integrations
    Ext.Wiki = Application("Wikipedia API", "External REST API")
    Ext.S3 = Application("AWS S3 Service", "Cloud Object Storage Service")

    # 6. Inter-System Communication
    
    # Client to Server
    (App.React, App.AFrame) >> Edge(label="JSON/REST Requests") >> App.Express
    App.Express >> Edge(label="JSON Responses") >> (App.React, App.AFrame)

    # Server to External
    App.Controllers >> Edge(label="Fetches Articles") >> Ext.Wiki
    App.Controllers >> Edge(label="Uploads/Downloads") >> Ext.S3

    # Asset Loading (Client to Storage)
    App.AFrame >> Edge(label="Loads Skybox Assets") >> Stor.S3