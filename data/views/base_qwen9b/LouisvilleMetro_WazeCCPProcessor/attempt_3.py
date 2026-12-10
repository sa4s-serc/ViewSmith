from diagrams import Diagram, Container, Service, Entity, Group, EdgeStyle, Direction
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.aws.network import APIGateway
from diagrams.aws.management import CloudWatch
from diagrams.aws.queue import SQS
from diagrams.aws.security import IAM
from diagrams.onprem.iac import Terraform
from diagrams.programming.language import Python, Typescript
from diagrams.gis import Leaflet
from diagrams import EdgeStyle

with Diagram("LouisvilleMetro_WazeCCPProcessor Architecture", show=False, direction=Direction.TOP_DOWN, scale=1.3):

    # --- Infrastructure & IaC ---
    infra_layer = Group("Infrastructure & IaC")
    with infra_layer:
        terraform = Terraform("Terraform IaC", "Provisioning")
        iam = IAM("IAM Roles", "Security & Permissions")
        aws_cloud = Entity("AWS Cloud", "Provider")

    # --- External & Ingestion ---
    ingestion_layer = Group("Data Ingestion Pipeline")
    with ingestion_layer:
        waze_external = Entity("Waze CCP System", "External Data Source", shape="cylinder")
        incoming_s3 = S3("Incoming S3 Bucket", "Raw Artifacts")
        clock = CloudWatch("CloudWatch Timer", "2m Trigger")
        fetcher = Lambda("Lambda: Automated Fetcher", "Python")
        staging_s3 = S3("Staging S3 Bucket", "Buffered Storage")
        queue = SQS("SQS Queue", "Message Broker")

    # --- Processing Core ---
    processing_layer = Group("ETL Processing Core")
    with processing_layer:
        main_processor = Lambda("Lambda: Main Processor", "Orchestrator")
        throttle = Entity("Throttle Logic", "Concurrency Control")
        
        workers_group = Group("Parallel Workers")
        with workers_group:
            alert_proc = Lambda("Lambda: Alerts Processor", "Typescript")
            jam_proc = Lambda("Lambda: Jams Processor", "Typescript")
            irr_proc = Lambda("Lambda: Irregularities Processor", "Typescript")
        
        dedup = Entity("Hybrid ID Generator", "Hash-Based Deduplication")
        db_utils = Entity("db/commands.ts", "UPSERT Logic")

    # --- Data Persistence ---
    database = Aurora("PostgreSQL (Aurora)", "Normalized Data Store")

    # --- API & Logic Layer ---
    api_layer = Group("API & Query Layer")
    with api_layer:
        api_gateway = APIGateway("API Gateway", "REST API")
        query_builder = Entity("getJamsListQueryBuilder.ts", "Query Logic")
        models = Entity("api-models/", "API Models & Validation")
        db_connect = Entity("connectionPool.ts", "Connection Pooling")

    # --- Visualization Layer ---
    frontend = Group("Visualization Layer")
    with frontend:
        map_view = Leaflet("Leaflet.js Map", "Interactive Map")
        config = Entity("apiUrl.js", "Configuration Endpoint")

    # --- Connections: Infrastructure ---
    terraform - EdgeStyle.LINK["Provisions"] -> aws_cloud
    terraform - EdgeStyle.LINK["Manages"] -> incoming_s3
    terraform - EdgeStyle.LINK["Manages"] -> staging_s3
    terraform - EdgeStyle.LINK["Manages"] -> queue
    terraform - EdgeStyle.LINK["Manages"] -> database
    terraform - EdgeStyle.LINK["Manages"] -> api_gateway
    terraform - EdgeStyle.LINK["Manages"] -> frontend
    terraform - EdgeStyle.LINK["Defines"] -> iam

    # --- Connections: Ingestion Flow ---
    waze_external - EdgeStyle.LINK["Provides Data"] -> incoming_s3
    incoming_s3 - EdgeStyle.LINK["Validates & Uploads"] -> staging_s3
    staging_s3 - EdgeStyle.LINK["Triggers"] -> queue
    clock - EdgeStyle.LINK["Schedules"] -> fetcher
    fetcher - EdgeStyle.LINK["Stores"] -> staging_s3
    queue - EdgeStyle.LINK["Dispatches Event"] -> main_processor

    # --- Connections: Processing Flow ---
    main_processor - EdgeStyle.LINK["Coordinates"] -> throttle
    main_processor - EdgeStyle.LINK["Generates Hash"] -> dedup
    dedup - EdgeStyle.LINK["Validates"] -> database
    
    throttle - EdgeStyle.LINK["Parallel Invoke"] -> alert_proc
    throttle - EdgeStyle.LINK["Parallel Invoke"] -> jam_proc
    throttle - EdgeStyle.LINK["Parallel Invoke"] -> irr_proc
    
    alert_proc - EdgeStyle.LINK["Writes"] -> database
    jam_proc - EdgeStyle.LINK["Writes"] -> database
    irr_proc - EdgeStyle.LINK["Writes"] -> database
    db_utils - EdgeStyle.LINK["Executes UPSERT"] -> database
    main_processor - EdgeStyle.LINK["Uses Pool"] -> db_connect

    # --- Connections: API & Frontend ---
    database - EdgeStyle.LINK["Serves Data"] -> query_builder
    query_builder - EdgeStyle.LINK["Validates"] -> models
    models - EdgeStyle.LINK["Routes To"] -> api_gateway
    api_gateway - EdgeStyle.LINK["Hosts Endpoints"] -> database
    api_gateway - EdgeStyle.LINK["Serves Data To"] -> config
    config - EdgeStyle.LINK["Configures"] -> map_view
    map_view - EdgeStyle.LINK["Displays Visualization"] -> frontend

    # Layout Adjustments
    infra_layer.to_back()
    aws_cloud.to_back()