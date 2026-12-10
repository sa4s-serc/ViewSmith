from diagrams import Diagram, Container, Service, Entity, Group, EdgeStyle
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.aws.network import APIGateway
from diagrams.aws.management import CloudWatch
from diagrams.aws.iot import LambdaEventSources
from diagrams.onprem.iac import Terraform
from diagrams.programming.language import Python, Typescript
from diagrams import EdgeStyle

with Diagram("LouisvilleMetro_WazeCCPProcessor Architecture", show=False, direction="TB", scale=1.2):

    # Infrastructure & IaC
    infra_layer = Group("Infrastructure (IaC)")
    with infra_layer:
        terraform = Terraform("Terraform IaC")

    # External & Ingestion
    ingestion_layer = Group("Data Ingestion Pipeline")
    with ingestion_layer:
        waze = Entity("Waze CCP System", "External Data Source", shape="cylinder")
        incoming_s3 = S3("Incoming S3 Bucket", "Raw Artifacts")
        timer = CloudWatch("CloudWatch Timer (2m)")
        fetcher = Lambda("Lambda: Automated Fetcher")
        staging_s3 = S3("Staging S3 Bucket", "Buffered Storage")
        sqs = LambdaEventSources("SQS Queue", "Message Broker")

    # Processing Core
    processing_layer = Group("ETL Processing Core")
    with processing_layer:
        main_processor = Lambda("Lambda: Main Processor (Orchestrator)")
        throttle = Entity("Throttle Logic", "Concurrency Control")
        parallel_group = Group("Parallel Processing Workers")
        with parallel_group:
            alert_proc = Lambda("Lambda: Alerts Processor")
            jam_proc = Lambda("Lambda: Jams Processor")
            irr_proc = Lambda("Lambda: Irregularities Processor")
        
        dedup_logic = Entity("Hybrid ID Generator", "Hash-Based Deduplication")
        db_commands = Entity("db/commands.ts", "UPSERT Logic")

    # Data Layer
    database = Aurora("PostgreSQL (Aurora)", "Normalized Data Store")

    # API Layer
    api_layer = Group("API & Query Layer")
    with api_layer:
        api_gateway = APIGateway("API Gateway (REST)")
        query_builder = Entity("getJamsListQueryBuilder.ts", "Query Builder")
        api_models = Entity("api-models/", "API Models & Validation")

    # Visualization Layer
    frontend = Group("Visualization Layer")
    with frontend:
        map_view = Entity("Leaflet.js Map View", "Interactive Map")

    # Connections: Infrastructure
    terraform - EdgeStyle.LINK["Provisions"] -> incoming_s3
    terraform - EdgeStyle.LINK["Provisions"] -> staging_s3
    terraform - EdgeStyle.LINK["Provisions"] -> sqs
    terraform - EdgeStyle.LINK["Provisions"] -> database
    terraform - EdgeStyle.LINK["Provisions"] -> api_gateway
    terraform - EdgeStyle.LINK["Provisions"] -> frontend

    # Connections: Ingestion Flow
    waze - EdgeStyle.LINK["Fetches"] -> incoming_s3
    incoming_s3 - EdgeStyle.LINK["Validates/Uploads"] -> staging_s3
    staging_s3 - EdgeStyle.LINK["Triggers"] -> sqs
    timer - EdgeStyle.LINK["Triggers"] -> fetcher
    fetcher - EdgeStyle.LINK["Stores"] -> staging_s3
    sqs - EdgeStyle.LINK["Triggers"] -> main_processor

    # Connections: Processing & DB
    main_processor - EdgeStyle.LINK["Dispatches"] -> throttle
    throttle - EdgeStyle.LINK["Parallel Invoke"] -> alert_proc
    throttle - EdgeStyle.LINK["Parallel Invoke"] -> jam_proc
    throttle - EdgeStyle.LINK["Parallel Invoke"] -> irr_proc
    
    # Deduplication Flow
    main_processor - EdgeStyle.LINK["Generates Hash"] -> dedup_logic
    dedup_logic - EdgeStyle.LINK["Checks/Updates"] -> database
    db_commands - EdgeStyle.LINK["Executes UPSERT"] -> database
    alert_proc - EdgeStyle.LINK["Writes"] -> database
    jam_proc - EdgeStyle.LINK["Writes"] -> database
    irr_proc - EdgeStyle.LINK["Writes"] -> database

    # Connections: API & Frontend
    database - EdgeStyle.LINK["Feeds"] -> query_builder
    query_builder - EdgeStyle.LINK["Validates"] -> api_models
    api_models - EdgeStyle.LINK["Exposes"] -> api_gateway
    api_gateway - EdgeStyle.LINK["Hosts Endpoints"] -> database
    api_gateway - EdgeStyle.LINK["Serves Data To"] -> map_view
    map_view - EdgeStyle.LINK["Displays Visualization"] -> frontend

    # Layout adjustments
    infra_layer.to_back()