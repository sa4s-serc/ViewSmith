from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda
from diagrams.aws.database import Dynamodb
from diagrams.aws.network import APIGateway, APIGatewayCustomDomain
from diagrams.onprem.network import Internet
from diagrams.programming.language import Java
from diagrams.programming.framework import Google
from diagrams.generic import ExternalSystem
from diagrams.aws.integration import EventBridge
from diagrams.aws.security import IAM
from diagrams.aws.management import CloudWatch
from diagrams.aws.storage import S3

with Diagram("Retweet Leaderboard Architecture", show_owner=True, direction="TB"):
    
    # Client Layer
    with Cluster("Client Layer"):
        browser = ExternalSystem("Web Browser")
        browser << APIGatewayCustomDomain("leaderboard.jlhood.com")
        
    # API Gateway & Network
    api_gateway = APIGateway("API Gateway")
    api_gateway << IAM("API Key / IAM Role")
    
    # Event Source (Twitter)
    twitter = ExternalSystem("Twitter Search API")
    twitter << ExternalSystem("Event Source")
    
    # Serverless Compute Layer
    with Cluster("Serverless Compute Layer"):
        processor = Lambda("TweetProcessorHandler")
        processor << Java("Java Lambda")
        processor << Google("Dagger DI Framework")
        
        reader = Lambda("GetLeaderboardHandler")
        reader << Java("Java Lambda")
        reader << Google("Dagger DI Framework")
        
        # Add annotations for behavior
        processor << Box("Ingestion Path", style="filled", fill="white", color="grey")
        reader << Box("Reporting Path", style="filled", fill="white", color="grey")
        
    # Data Layer
    with Cluster("Data Layer"):
        leaderboard_db = Dynamodb("leaderboard-table")
        leaderboard_db << Dynamodb("Single Record Pattern")
        leaderboard_db << CloudWatch("CloudWatch Logs")
        
    # Control & Orchestration
    with Cluster("Orchestration & Management"):
        event_bridge = EventBridge("EventBridge")
        event_bridge << Box("Event Bus", style="filled", fill="white", color="grey")

    # Connections: Client to Gateway
    browser >> api_gateway
    
    # Connections: API Gateway to Lambdas
    api_gateway >> processor
    api_gateway >> reader
    
    # Connections: Ingestion Path (Twitter -> LB)
    twitter >> processor
    processor >> leaderboard_db
    
    # Connections: Reporting Path (LB -> Reader)
    leaderboard_db >> reader
    reader >> browser
    
    # Optional: Event Bus for decoupling (implied by serverless event-driven nature)
    # processor >> event_bridge
    # event_bridge >> reader

    # Styling
    processor.to_processor = "HTTP"
    reader.to_reader = "HTTP"
    processor.to_leaderboard_db = "DynamoDB Upsert (Optimistic Locking)"
    reader.to_leaderboard_db = "DynamoDB Get"
    browser.to_api_gateway = "HTTPS"

    # Add notes for architectural patterns
    processor.add_note("Uses Strategy Pattern for Sorting")
    reader.add_note("Returns Pre-sorted JSON")
    leaderboard_db.add_note("Concurrent Write Handling")