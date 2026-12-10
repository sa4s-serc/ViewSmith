from diagrams import Diagram, Edge
from diagrams.aws.compute import Lambda, StepFunctions
from diagrams.aws.storage import S3, DynamoDB
from diagrams.aws.database import ElastiCache
from diagrams.aws.integration import EventBridge, AppSync, Pinpoint, Kinesis, Amplify
from diagrams.aws.network import VPC, PrivateSubnet, PublicSubnet
from diagrams.aws.security import ACM, KMS, WAF
from diagrams.programming.web import NextJs
from diagrams.onprem.iac import Docker
from diagrams.programming.language import Ruby, NodeJS
from diagrams.generic.os import Linux
from diagrams.programming.flowchart import StartEnd, Process

with Diagram("AWS News Aggregator - Event-Driven Serverless Architecture", show=False, direction="RL"):
    # --- Actors & Clients ---
    User = StartEnd(name="End User", folder="Client")
    FrontendSPA = NextJs(name="Next.js SPA", folder="Client")
    AnalyticsClient = Process(name="Client Analytics", folder="Client")

    # --- Edge / Gateway Layer ---
    Internet = StartEnd(name="Internet", folder="Network")
    CloudFront = Process(name="CloudFront CDN (Optional)", folder="Network")
    WAF = WAF(name="WAF", folder="Security")
    ALB = Process(name="ALB (Public)", folder="Network")
    HTTPS = ACM(name="ACM Cert", folder="Security")

    # --- Public API Layer ---
    HTTPAPI = Lambda(name="HTTP API (Content)", folder="API")
    GraphQLAPI = AppSync(name="AppSync (GraphQL)", folder="API")

    # --- Private Network & Data ---
    VPC = VPC(name="VPC (Isolated)", folder="Infrastructure")
    PrivateSubnet = PrivateSubnet(name="Private Subnet", folder="Network")
    RedisCache = ElastiCache(name="ElastiCache (Redis)", folder="Cache")
    
    # Data Stores
    DynamoDB = DynamoDB(name="DynamoDB (Source)", folder="Data")
    S3Bucket = S3(name="S3 (Assets/Markdown)", folder="Data")

    # --- Ingestion Pipeline ---
    StateMachine = StepFunctions(name="Step Functions Orchestrator", folder="Ingestion")
    FeedParser = Lambda(name="Ruby 2.7 Feed Parser", folder="Ingestion")
    ImageProcessor = Lambda(name="Image Processor (Sharp)", folder="Ingestion")
    
    # --- Analytics Pipeline ---
    PinpointStream = Process(name="Pinpoint Stream", folder="Analytics")
    KinesisStream = Kinesis(name="Kinesis Firehose", folder="Analytics")
    AnalyticsProc = Lambda(name="Analytics Processor", folder="Analytics")

    # --- Build & Infrastructure ---
    AmplifyConsole = Amplify(name="Amplify Console", folder="CI/CD")
    CustomBuild = Docker(name="Custom Docker (Node+Ruby)", folder="Build")
    LambdaLayerRuby = Process(name="Layer: Ruby Gems", folder="Layers")
    LambdaLayerSharp = Process(name="Layer: Sharp.js", folder="Layers")
    LambdaLayerRedcarpet = Process(name="Layer: RedCarpet", folder="Layers")
    SSMParams = Process(name="SSM Parameter Store", folder="Config")

    # --- Connections: Client & Gateway ---
    User >> Internet
    User >> AnalyticsClient
    FrontendSPA >> CloudFront
    CloudFront >> HTTPS
    HTTPS >> WAF
    WAF >> ALB
    ALB >> HTTPAPI
    ALB >> GraphQLAPI
    AnalyticsClient >> Internet

    # --- Connections: Ingestion & Event Bus ---
    EventBus = EventBridge(name="EventBridge Bus", folder="Events")
    CloudWatchRule = Process(name="CloudWatch Rule", folder="Events")
    
    # Ingestion Flow
    StateMachine >> FeedParser
    FeedParser >> CloudWatchRule
    CloudWatchRule >> EventBus
    EventBus >> FeedParser  # Trigger for feed fetching
    
    # Data Flow
    FeedParser >> DynamoDB
    FeedParser >> S3Bucket
    ImageProcessor >> S3Bucket
    StateMachine >> ImageProcessor

    # --- Connections: Services & Caching ---
    GraphQLAPI >> RedisCache
    HTTPAPI >> S3Bucket
    HTTPAPI >> DynamoDB
    FrontendSPA >> GraphQLAPI
    FrontendSPA >> HTTPAPI
    FrontendSPA >> ImageProcessor  # On-miss generation

    # --- Connections: Analytics ---
    PinpointStream >> KinesisStream
    KinesisStream >> AnalyticsProc
    AnalyticsProc >> RedisCache

    # --- Infrastructure & Build ---
    AmplifyConsole >> CustomBuild
    CustomBuild >> LambdaLayerRuby
    CustomBuild >> LambdaLayerSharp
    CustomBuild >> LambdaLayerRedcarpet
    SSMParams >> FeedParser
    SSMParams >> HTTPAPI
    SSMParams >> StateMachine

    # --- VPC Placement & Security ---
    # Lambdas and DB in private subnet
    (FeedParser, ImageProcessor, HTTPAPI, GraphQLAPI, AnalyticsProc) >> PrivateSubnet
    (RedisCache, DynamoDB, S3Bucket) >> PrivateSubnet
    # Public resources
    (AmplifyConsole, CustomBuild, EventsBus) >> PublicSubnet

    # --- Logical Relationships (Dashed Lines) ---
    # Dependency on Layers
    FeedParser -. "Uses" -. LambdaLayerRuby
    ImageProcessor -. "Uses" -. LambdaLayerSharp
    HTTPAPI -. "Uses" -. LambdaLayerRedcarpet
    
    # Data Relationships
    GraphQLAPI -. "Direct Resolver" -. RedisCache
    RedisCache -. "Cache Hit" -. DynamoDB
    S3Bucket -. "Stores Source" -. DynamoDB
    
    # Security
    HTTPS -. "Protects" -. ALB
    WAF -. "Filters" -. HTTPS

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
    PrivateSubnet.style("stroke:#2c3e50;stroke-dasharray: 5 5")