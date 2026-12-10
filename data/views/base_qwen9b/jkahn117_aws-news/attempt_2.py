from diagrams import Diagram, Edge
from diagrams.aws.compute import Lambda, StepFunctions
from diagrams.aws.storage import S3, DynamoDB
from diagrams.aws.database import ElastiCache
from diagrams.aws.integration import EventBridge, AppSync, Pinpoint, Kinesis, Amplify
from diagrams.aws.network import VPC, PrivateSubnet
from diagrams.programming.web import NextJs
from diagrams.onprem.iac import Docker
from diagrams.programming.language import Ruby, NodeJS
from diagrams.generic.os import Linux
from diagrams.programming.flowchart import StartEnd, Process

with Diagram("AWS News Aggregator - Event-Driven Serverless Architecture", show=False):
    # --- External Actors ---
    User = StartEnd(name="User", folder="Client")
    BuildPipeline = Process(name="AWS Amplify Console", folder="Client")
    
    # --- Client Side ---
    FrontendSPA = Process(name="Next.js SPA", folder="Client")
    AnalyticsTracker = Process(name="Client Analytics", folder="Client")
    
    # --- Network & Security ---
    Internet = StartEnd(name="Internet", folder="Network")
    
    # --- AWS VPC Structure ---
    VPC = VPC(name="VPC (Isolated)", folder="Infrastructure")
    PrivateSubnet = PrivateSubnet(name="Private Subnet", folder="Infrastructure")
    
    # --- Core Data Stores ---
    RedisCache = ElastiCache(name="ElastiCache (Redis)", folder="Data")
    DynamoDB = DynamoDB(name="DynamoDB (Source of Truth)", folder="Data")
    S3Bucket = S3(name="S3 (Assets & Markdown)", folder="Data")
    
    # --- Ingestion Pipeline ---
    StateMachine = StepFunctions(name="Step Functions Orchestrator", folder="Ingestion")
    FeedParser = Lambda(name="Ruby 2.7 Feed Parser", folder="Ingestion")
    ImageProcessor = Lambda(name="Image Processor (Sharp)", folder="Ingestion")
    
    # --- Service Layer ---
    ContentService = Lambda(name="Content Service (Render)", folder="Services")
    ImageService = Lambda(name="Image Service (On-Miss)", folder="Services")
    AnalyticsProc = Lambda(name="Analytics Processor", folder="Analytics")
    
    # --- Event Bus & APIs ---
    EventBus = EventBridge(name="EventBridge Bus", folder="Events")
    GraphQLAPI = AppSync(name="AppSync GraphQL", folder="API")
    
    # --- Build Infrastructure ---
    CustomDocker = Docker(name="Custom Build Image (Node+Ruby)", folder="Build")
    LambdaLayerRuby = Process(name="Lambda Layer: Ruby Gems", folder="Layers")
    LambdaLayerSharp = Process(name="Lambda Layer: Sharp.js", folder="Layers")
    LambdaLayerRedcarpet = Process(name="Lambda Layer: RedCarpet", folder="Layers")

    # --- Build & Deployment Flow ---
    User >> BuildPipeline
    BuildPipeline >> CustomDocker
    CustomDocker >> LambdaLayerRuby
    CustomDocker >> LambdaLayerSharp
    CustomDocker >> LambdaLayerRedcarpet

    # --- Client Interaction ---
    User >> Internet
    User >> AnalyticsTracker
    FrontendSPA >> Internet
    AnalyticsTracker >> Internet

    # --- Ingestion Flow ---
    FeedParser >> StateMachine
    StateMachine >> FeedParser
    FeedParser >> EventBus
    EventBus >> FeedParser
    FeedParser >> DynamoDB
    FeedParser >> S3Bucket
    ImageProcessor >> S3Bucket
    StateMachine >> ImageProcessor

    # --- Service Flow ---
    FrontendSPA >> ContentService
    ContentService >> S3Bucket >> DynamoDB
    FrontendSPA >> ImageService
    ImageService >> S3Bucket
    GraphQLAPI >> RedisCache
    GraphQLAPI >> DynamoDB
    FrontendSPA >> GraphQLAPI

    # --- Analytics Flow ---
    AnalyticsTracker >> Pinpoint
    Pinpoint >> Kinesis
    Kinesis >> AnalyticsProc
    AnalyticsProc >> RedisCache

    # --- VPC Placement ---
    FeedParser >> PrivateSubnet
    ImageProcessor >> PrivateSubnet
    ContentService >> PrivateSubnet
    ImageService >> PrivateSubnet
    AnalyticsProc >> PrivateSubnet
    RedisCache >> PrivateSubnet
    DynamoDB >> PrivateSubnet
    GraphQLAPI >> PrivateSubnet

    # --- Logical Relationships (Dotted Lines) ---
    FeedParser -. "Uses Layer" -. LambdaLayerRuby
    ImageProcessor -. "Uses Layer" -. LambdaLayerSharp
    ContentService -. "Uses Layer" -. LambdaLayerRedcarpet
    GraphQLAPI -. "Direct Resolver" -. RedisCache
    FrontendSPA -. "Lazy Load" -. ImageService

    # --- Styling ---
    User.style("fill:#2ecc71;fill-opacity:0.5")
    FrontendSPA.style("fill:#9b59b6;fill-opacity:0.5")
    StateMachine.style("fill:#e74c3c;fill-opacity:0.5")
    FeedParser.style("fill:#e74c3c;fill-opacity:0.5")
    RedisCache.style("fill:#1abc9c;fill-opacity:0.5")
    DynamoDB.style("fill:#34495e;fill-opacity:0.5")
    S3Bucket.style("fill:#34495e;fill-opacity:0.5")
    LambdaLayerRuby.style("fill:#f39c12;fill-opacity:0.5")
    LambdaLayerSharp.style("fill:#f39c12;fill-opacity:0.5")
    LambdaLayerRedcarpet.style("fill:#f39c12;fill-opacity:0.5")
    VPC.style("fill:#ecf0f1;stroke:#2c3e50;stroke-width:2px")