from diagrams import Diagram, Cluster
from diagrams.programming.language import Python, TypeScript
from diagrams.onprem.web import Nginx
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.storage import S3
from diagrams.onprem.devops import Docker, GithubActions
from diagrams.onprem.network import CloudFront
from diagrams.generic import API, Process
from diagrams.programming.framework import Click
from diagrams.generic.os import Linux
from diagrams.k8s.controlplane import K8s
from diagrams.onprem.vcs import Git

with Diagram("USDS Justice40 Tool - High Level Architecture", show_nested=False, direction="TB"):

    # --- User Layer ---
    with Cluster("End Users"):
        UserBrowser("Map Viewer / Data Analyst")

    # --- Presentation Layer (Frontend) ---
    with Cluster("Frontend Client (Gatsby/React)"):
        FrontendServer("Gatsby Static Site")
        MapComponent("J40Map (MapLibre GL JS)")
        DetailPanel("Area Detail / SidePanel")
        i18nModule("i18n / USWDS")

    # --- API / Serving Layer ---
    with Cluster("Data Serving & API"):
        ServingEngine("Node.js Data Server")
        MapTiles("MVT / GeoJSON Tiles")
        MetadataAPI("Metadata API")

    # --- Data Processing Layer (Backend) ---
    with Cluster("Data Pipeline (Python Backend)"):
        Orchestration("application.py (Click CLI)")
        Extractor("ETL Extractor")
        Processor("Score N Communities")
        OutputGen("Map Tile Generator")

    # --- Data Sources & Storage ---
    with Cluster("Data Sources & Storage"):
        RawData("Raw Census/API Data")
        Database("PostgreSQL (Intermediate)")
        BlobStorage("AWS S3 / Blob Storage")
        GeoLib("GeoPandas / Shapely")

    # --- Infrastructure & CI/CD ---
    with Cluster("Infrastructure & DevOps"):
        Container("Docker Containers")
        CI_CD("GitHub Actions")
        CDN("CloudFront")
        LB("ALB / Load Balancer")

    # --- Connections ---
    UserBrowser >> MapComponent
    UserBrowser >> DetailPanel

    MapComponent <<-- MapTiles
    DetailPanel <<-- MetadataAPI

    FrontendServer <<-- ServingEngine
    ServingEngine >> MapTiles
    ServingEngine >> MetadataAPI

    Orchestration >> Extractor
    Extractor >> Processor
    Processor >> OutputGen

    Extractor <<-- RawData
    Processor >> Database
    OutputGen >> BlobStorage
    OutputGen >> MapTiles

    Database >> ServingEngine
    BlobStorage >> ServingEngine

    Orchestration >> GeoLib
    Processor >> GeoLib

    # Infrastructure Flows
    CI_CD >> Orchestration
    CI_CD >> FrontendServer
    ServingEngine <<-- LB
    LB <<-- CDN
    ServingEngine >> CDN

    # Technology Styling
    FrontendServer.font = "20px"
    MapComponent.font = "18px"
    Orchestration.font = "18px"
    Processor.font = "18px"

    UserBrowser.title = "User"
    FrontendServer.title = "Gatsby Client"
    Orchestration.title = "Pipeline Orch"
    MapComponent.title = "Map Render"