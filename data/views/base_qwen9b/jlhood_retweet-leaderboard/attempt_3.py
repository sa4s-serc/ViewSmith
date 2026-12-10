from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda
from diagrams.aws.database import Dynamodb
from diagrams.aws.network import APIGateway
from diagrams.onprem.network import Internet
from diagrams.programming.language import Java
from diagrams.programming.framework import Dagger
from diagrams.generic import ExternalSystem
from diagrams.aws.integration import EventBridge
from diagrams.aws.security import IAM
from diagrams.aws.management import CloudWatch
from diagrams.aws.storage import S3

with Diagram("Retweet Leaderboard Architecture", show_owner=True, direction="TB", scale=1.2):

    # Client Layer
    with Cluster("Client Layer"):
        browser = ExternalSystem("Web Browser")
        browser << APIGateway("leaderboard.jlhood.com")
        browser.add_note("Polls API every 3s")

    # API Gateway & Networking
    api_gateway = APIGateway("API Gateway")
    api_gateway << IAM("API Key / IAM Role")
    api_gateway.add_note("Exposes Ingestion & Reporting Endpoints")

    # Event Source (Twitter)
    twitter = ExternalSystem("Twitter Search API")
    twitter << ExternalSystem("Event Source")
    twitter.add_note("Filters: SearchText, Exclude Native Retweets")

    # Serverless Compute Layer
    with Cluster("Serverless Compute Layer"):
        processor = Lambda("TweetProcessorHandler")
        processor << Java("Java Lambda")
        processor << Dagger("Dagger DI Framework")
        processor.add_note("Ingestion Path: Batch Processing")

        reader = Lambda("GetLeaderboardHandler")
        reader << Java("Java Lambda")
        reader << Dagger("Dagger DI Framework")
        reader.add_note("Reporting Path: Read-Heavy")

    # Data Layer
    with Cluster("Data Layer"):
        leaderboard_db = Dynamodb("leaderboard-table")
        leaderboard_db << Dynamodb("Single Record Pattern")
        leaderboard_db.add_note("id: 'leaderboard'")
        leaderboard_db.add_note("Concurrent Write Handling via Version Attributes")

    # Control & Orchestration
    with Cluster("Orchestration & Management"):
        event_bridge = EventBridge("EventBridge")
        event_bridge << Box("Event Bus", style="filled", fill="white", color="grey")
        event_bridge.add_note("Decoupling & Scheduling")

    # Connections
    # Client to Gateway
    browser >> api_gateway

    # API Gateway to Lambdas (HTTP)
    api_gateway >> processor
    api_gateway >> reader

    # Ingestion Path: Twitter -> Processor -> DB
    twitter >> processor
    processor >> leaderboard_db
    processor.add_note("Update Logic: Optimistic Locking")

    # Reporting Path: DB -> Reader -> Browser
    leaderboard_db >> reader
    reader >> browser
    reader.add_note("Returns Pre-sorted JSON")

    # Optional: Event Bus for decoupling (implied by serverless event-driven nature)
    processor >> event_bridge
    event_bridge >> reader

    # Styling
    processor.to_processor = "HTTP Request"
    reader.to_reader = "HTTP Request"
    processor.to_leaderboard_db = "DynamoDB Upsert (Optimistic Locking)"
    reader.to_leaderboard_db = "DynamoDB Get"
    browser.to_api_gateway = "HTTPS Poll"

    # Add notes for architectural patterns
    processor.add_note("Strategy Pattern for Sorting")
    reader.add_note("Returns Pre-sorted JSON")
    leaderboard_db.add_note("Concurrent Write Handling")
    processor.add_note("Dagger Singleton Injection")
    reader.add_note("Dagger Singleton Injection")