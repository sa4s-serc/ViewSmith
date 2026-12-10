from diagrams import Diagram, Container, Service, Entity
from diagrams.onprem.queue import RabbitMQ
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.aws.network import APIGateway
from diagrams.aws.management import CloudWatch
from diagrams.gis.javascript import Leaflet
from diagrams.programming.language import Python, Typescript
from diagrams import Group, EdgeStyle
from diagrams import Box
from diagrams.aws.compute import EC2
from diagrams.onprem.iac import Terraform

with Diagram("LouisvilleMetro_WazeCCPProcessor Architecture", show=False):

    # Infrastructure Layer
    infra = Group("Infrastructure (Terraform)")
    with infra:
        terraform = EC2("Terraform IaC")

    # External Data Source
    waze = Box("External", "Waze CCP System")
    raw_data = S3("Incoming S3 Bucket")

    # Ingestion Pipeline
    ingestion = Group("Ingestion Pipeline")
    with ingestion:
        timer = CloudWatch("CloudWatch Timer (2m)")
        fetcher = Lambda("Lambda: Automated Fetcher")
        buffer = S3("Staging S3 Bucket")
        queue = RabbitMQ("SQS Queue")

    # ETL / Processing Core
    processing = Group("ETL Processing Core")
    with processing:
        main_processor = Lambda("Lambda: Main Processor (Orchestrator)")
        throttle = Lambda("Throttle Logic")
        parallel_group = Box("Parallel Processing")
        with parallel_group:
            alert_proc = Lambda("Lambda: Alerts Processor")
            jam_proc = Lambda("Lambda: Jams Processor")
            irr_proc = Lambda("Lambda: Irregularities Processor")

        db_logic = Entity("db/commands.ts", "DB Logic (UPSERT)")
        dedup = Entity("Hybrid ID Generator (Hash)")

    # Data Layer
    database = Aurora("PostgreSQL (Aurora)")

    # API & Query Layer
    api = Group("API & Query Layer")
    with api:
        api_gateway = APIGateway("API Gateway (REST)")
        query_builder = Entity("getJamsListQueryBuilder.ts", "Query Builder")
        api_models = Entity("api-models/", "API Models")

    # Visualization Layer
    frontend = Group("Visualization Layer")
    with frontend:
        map_view = Leaflet("Leaflet.js Map View")

    # Connection Flow
    # Data Source -> Ingestion
    waze - EdgeStyle.CURVED["Fetches"] -> raw_data
    raw_data - EdgeStyle.CURVED["Validates/Uploads"] -> buffer
    buffer - EdgeStyle.CURVED["Triggers"] -> queue

    # CloudWatch triggers Fetcher
    timer - EdgeStyle.CURVED["Triggers"] -> fetcher

    # Fetcher -> Ingestion Queue
    fetcher - EdgeStyle.CURVED["Stores"] -> buffer
    buffer - EdgeStyle.CURVED["Sends Message"] -> queue

    # Queue -> Processor
    queue - EdgeStyle.CURVED["Triggers"] -> main_processor

    # Processor Logic
    main_processor - EdgeStyle.CURVED["Dispatches"] -> throttle
    throttle - EdgeStyle.CURVED["Parallel Invoke"] -> alert_proc
    throttle - EdgeStyle.CURVED["Parallel Invoke"] -> jam_proc
    throttle - EdgeStyle.CURVED["Parallel Invoke"] -> irr_proc

    # Processing to DB
    alert_proc - EdgeStyle.CURVED["UPSERT"] -> database
    jam_proc - EdgeStyle.CURVED["UPSERT"] -> database
    irr_proc - EdgeStyle.CURVED["UPSERT"] -> database

    # Deduplication
    main_processor - EdgeStyle.CURVED["Generates Hash ID"] -> dedup
    dedup - EdgeStyle.CURVED["Checks DB"] -> database

    # DB Logic
    db_logic - EdgeStyle.CURVED["Uses"] -> database

    # API Layer
    database - EdgeStyle.CURVED["Feeds"] -> query_builder
    query_builder - EdgeStyle.CURVED["Validates"] -> api_models
    api_models - EdgeStyle.CURVED["Exposes"] -> api_gateway
    api_gateway - EdgeStyle.CURVED["Hosts"] -> database

    # Frontend
    api_gateway - EdgeStyle.CURVED["Serves Data To"] -> map_view
    map_view - EdgeStyle.CURVED["Displays"] -> frontend

    # Terraform manages everything
    terraform - EdgeStyle.CURVED["Provisions"] -> raw_data
    terraform - EdgeStyle.CURVED["Provisions"] -> buffer
    terraform - EdgeStyle.CURVED["Provisions"] -> queue
    terraform - EdgeStyle.CURVED["Provisions"] -> database
    terraform - EdgeStyle.CURVED["Provisions"] -> api_gateway
    terraform - EdgeStyle.CURVED["Provisions"] -> frontend