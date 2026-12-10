from diagrams import Diagram, Edge
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.storage import DynamoDB, S3
from diagrams.aws.database import ElastiCache
from diagrams.aws.integration import EventBridge, StepFunctions, AppSync
from diagrams.aws.network import VPC, PrivateSubnet, PublicSubnet, ALB, APIGateway
from diagrams.programming.web import NextJs, React
from diagrams.onprem.iac import Docker
from diagrams.aws.ml import Sharp
from diagrams.aws.analytics import Kinesis, Pinpoint
from diagrams.generic.os import Linux
from diagrams.aws.management import CloudWatch
from diagrams.programming.flowchart import StartEnd, Process, Decision

with Diagram("AWS News Aggregator - Event-Driven Serverless Architecture", show=False):
    # --- External Actors ---
    User = StartEnd(name="User", shape=StartEnd(), folder="Client")
    AmplifyConsole = Process(name="AWS Amplify Console", folder="Client")
    
    # --- Client Side ---
    FrontendSPA = Process(name="Next.js SPA", folder="Client")
    FrontendLegacy = Process(name="Legacy CRA (Bulma)", folder="Client")
    AnalyticsTracker = Process(name="Client Analytics (Pinpoint)", folder="Client")
    
    # --- Network & Security ---
    Internet = StartEnd(name="Internet", shape=StartEnd(), folder="Network")
    ALB = ALB(name="Application Load Balancer", folder="Network")
    APIGateway = APIGateway(name="API Gateway", folder="Network")
    
    # --- AWS VPC Structure ---
    VPC = VPC(name="VPC", folder="Infrastructure")
    PublicSubnet = PublicSubnet(name="Public Subnet", folder="Infrastructure")
    PrivateSubnet = PrivateSubnet(name="Private Subnet", folder="Infrastructure")
    
    # --- Client Connections ---
    User >> Internet
    Internet >> ALB
    Internet >> APIGateway
    AmplifyConsole >> Internet
    
    # --- Frontend Deployment ---
    ALB >> FrontendSPA
    ALB >> FrontendLegacy
    AnalyticsTracker >> Internet
    
    # --- Backend Services (Ingestion) ---
    IngestionOrchestrator = StepFunctions(name="Step Functions: aws-news-process-blog", folder="Ingestion")
    FeedParserLambda = Lambda(name="Ruby 2.7 Feed Parser", folder="Ingestion")
    ImageProcessorLambda = Lambda(name="Image Processor (Sharp.js)", folder="Ingestion")
    
    # --- Backend Services (Services) ---
    ContentServiceLambda = Lambda(name="Content Service (HTML Render)", folder="Services")
    ImageServiceLambda = Lambda(name="Image Service (Generate on Miss)", folder="Services")
    AnalyticsProcessor = Lambda(name="Analytics Processor", folder="Analytics")
    
    # --- Data Stores ---
    DynamoDB = DynamoDB(name="DynamoDB", folder="Data")
    S3 = S3(name="S3 Bucket", folder="Data")
    RedisCache = ElastiCache(name="ElastiCache (Redis)", folder="Data")
    
    # --- Event Bus ---
    EventBridge = EventBridge(name="EventBridge Bus", folder="Events")
    
    # --- Infrastructure Resources ---
    BuildDocker = Docker(name="Custom Build Docker", folder="Build")
    CloudWatchLogs = CloudWatch(name="CloudWatch Logs", folder="Ops")
    
    # --- Build Pipeline ---
    User >> BuildDocker
    BuildDocker >> AmplifyConsole
    
    # --- Frontend Data Flow ---
    FrontendSPA >> ContentServiceLambda
    ContentServiceLambda >> S3
    FrontendSPA >> ImageServiceLambda
    ImageServiceLambda >> S3
    FrontendSPA >> AnalyticsTracker
    
    # --- Ingestion Flow ---
    EventBridge >> FeedParserLambda
    FeedParserLambda >> DynamoDB
    FeedParserLambda >> S3
    FeedParserLambda >> IngestionOrchestrator
    IngestionOrchestrator >> ImageProcessorLambda
    ImageProcessorLambda >> S3
    
    # --- Service Flow ---
    AppSync >> RedisCache
    AppSync >> DynamoDB
    FrontendSPA >> AppSync
    
    # --- Analytics Flow ---
    AnalyticsTracker >> Pinpoint
    Pinpoint >> Kinesis
    Kinesis >> AnalyticsProcessor
    AnalyticsProcessor >> RedisCache
    
    # --- VPC Placement ---
    FeedParserLambda >> PrivateSubnet
    ImageProcessorLambda >> PrivateSubnet
    ContentServiceLambda >> PrivateSubnet
    ImageServiceLambda >> PrivateSubnet
    AnalyticsProcessor >> PrivateSubnet
    RedisCache >> PrivateSubnet
    DynamoDB >> PrivateSubnet
    S3 >> PrivateSubnet
    
    # --- Lambda Layers (Implicit via execution) ---
    FeedParserLambda -. "Ruby Gems (Layer)" - . BuildDocker
    ImageProcessorLambda -. "Sharp.js (Layer)" - . BuildDocker
    ContentServiceLambda -. "RedCarpet (Layer)" - . BuildDocker

    # --- Styling ---
    User.style("fill:#2ecc71;fill-opacity:0.5")
    AmplifyConsole.style("fill:#3498db;fill-opacity:0.5")
    FrontendSPA.style("fill:#9b59b6;fill-opacity:0.5")
    FrontendLegacy.style("fill:#e67e22;fill-opacity:0.5")
    IngestionOrchestrator.style("fill:#e74c3c;fill-opacity:0.5")
    ContentServiceLambda.style("fill:#f1c40f;fill-opacity:0.5")
    RedisCache.style("fill:#1abc9c;fill-opacity:0.5")
    S3.style("fill:#34495e;fill-opacity:0.5")
    DynamoDB.style("fill:#34495e;fill-opacity:0.5")
    VPC.style("fill:#ecf0f1;stroke:#2c3e50;stroke-width:2px")