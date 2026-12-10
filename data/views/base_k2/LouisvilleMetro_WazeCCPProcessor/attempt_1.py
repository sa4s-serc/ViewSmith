"""LouisvilleMetro Waze CCP Processor — Consolidated Repository Analysis

An AWS cloud data processing platform ingesting, transforming, and exposing Waze CCP traffic data
as a queryable relational database. End-to-end pipeline: scheduled Lambda downloads → S3 landing
zone → SNS/SQS event-driven processing → Aurora PostgreSQL → API Gateway query layer.
"""

from diagrams import Diagram, Edge

from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.database import Aurora
from diagrams.aws.network import APIGateway
from diagrams.aws.integration import SNS, SQS
from diagrams.aws.management import Cloudwatch
from diagrams.programming.language import Python
from diagrams.onprem.analytics import PowerBI
from diagrams.generic.network import Internet


with Diagram("LouisvilleMetro Waze CCP Processor", filename="waze_ccp_architecture", direction="LR"):
    # --- Stage 1: Data Retrieval ---
    download_lambda = Lambda("waze-data-download\n(CloudWatch cron every 2 min)")
    cloudwatch = Cloudwatch("CloudWatch Scheduler")
    s3_incoming = S3("S3 Incoming Bucket\n(landing zone for CCP JSON)")
    s3_processed = S3("S3 Processed Bucket\n(post-load archive, backfill zone)")

    cloudwatch >> Edge(label="schedule") >> download_lambda
    download_lambda >> Edge(label="fetch Waze CCP feed") >> Internet("Waze CCP JSON Feed")
    download_lambda >> Edge(label="write") >> s3_incoming
    download_lambda >> Edge(label="notify") >> sns

    # --- Stage 2: Data Processing (event-driven) ---
    process_lambda = Lambda(
        "waze-data-process\n(orchestrator: drain SQS, dedup by content hash,\npromise-parallel-throttle, ON CONFLICT upserts)"
    )
    alerts_lambda = Lambda("processDataAlerts")
    jams_lambda = Lambda("processDataJams")
    irregularities_lambda = Lambda("processDataIrregularities")
    db = Aurora("Aurora PostgreSQL\nwaze schema: files, alerts, jams, coordinates, irregularities")

    # Event-driven flow
    s3_incoming >> Edge(label="trigger") >> sns
    sns >> Edge(label="publish") >> sqs
    sqs >> Edge(label="poll") >> process_lambda
    process_lambda >> Edge(label="read JSON") >> s3_incoming
    process_lambda >> Edge(label="drain queue") >> sqs

    # Fan-out to sub-processors
    process_lambda >> Edge(label="invoke") >> alerts_lambda
    process_lambda >> Edge(label="invoke") >> jams_lambda
    process_lambda >> Edge(label="invoke") >> irregularities_lambda

    # Shared library note
    shared_lib = Python("shared-lib\n(entities, feed parsers, connection pooling, logging)")
    download_lambda << Edge(label="uses") << shared_lib
    process_lambda << Edge(label="uses") << shared_lib

    # Sub-processors write to DB
    alerts_lambda >> Edge(label="upsert alerts") >> db
    jams_lambda >> Edge(label="upsert jams + coordinates") >> db
    irregularities_lambda >> Edge(label="upsert irregularities") >> db

    # DB initialization Lambda
    db_init = Lambda("waze-db-initialize\n(version gating vs Terraform app-version)")
    db_init >> Edge(label="migrate schema") >> db

    # --- Stage 3: API Layer ---
    api_gateway = APIGateway("API Gateway\njams + jams-snapshot (CORS, whitelisted fields)")
    api_handler = Python("waze-data-api\n(query builders, StandardListRequest, wrappedHandler)")
    api_gateway << Edge(label="invoke") << api_handler
    api_handler >> Edge(label="query") >> db

    # Consumers
    powerbi = PowerBI("Power BI / CARTO")
    api_gateway >> Edge(label="HTTPS REST") >> Internet("External Consumers")
    Internet("External Consumers") >> Edge(label="query jams") >> api_gateway

    # Cross-cutting concerns
    terraform = Python("Terraform\n(IaC: VPC, Aurora, Lambda, SQS/SNS, API GW; CloudFormation alt)")
    terraform << Edge(label="defines") << download_lambda
    terraform << Edge(label="defines") << process_lambda
    terraform << Edge(label="defines") << db
    terraform << Edge(label="defines") << api_gateway

    # Retry alarm path
    alarm = Python("SNS alarm topic\n(self-retry if queue not drained before timeout)")
    sqs >> Edge(label="alarm", style="red") >> alarm
    alarm >> Edge(label="self-retry", style="red") >> process_lambda