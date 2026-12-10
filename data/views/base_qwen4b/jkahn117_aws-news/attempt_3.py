from diagrams.aws.general import Client, Internet, InternetGateway
from diagrams.aws.integrations import StepFunctions, AppSync, EventBridge, Kinesis, Lambda
from diagrams.aws.database import DynamoDB, ElastiCache
from diagrams.aws.storage import S3, S3ObjectLambdaAccessPoints
from diagrams.aws.compute import Lambda as AWSLambda, Amplify
from diagrams.aws.network import Route53, VPC, NATGateway
from diagrams.aws.management import CloudWatchEvent
from diagrams.programming.framework import NextJs, Ruby
from diagrams.programming.language import NodeJS

# Define Nodes
# Frontend Layer
nextjs_app = Node("Next.js App (next/)", shape="server", label="Next.js 10+ (SSG/SSR)", color="#3498db")
legacy_app = Node("Legacy Web App (web/)", shape="server", label="React Native/Web App", color="#95a5a6")
amplify_client = Node("Amplify Console", shape="server", label="DataSync", color="#1abc9c")
client_devices = Node("Client Devices", shape="client", label="Users", color="#2ecc71")

# Backend Ingestion & Processing Pipeline
step_functions = StepFunctions("State Machine", shape="process", label="Orchestration", color="#f39c12")
ruby_script = Node("Ruby Script (feedjira)", shape="cylinder", label="RSS Parser", color="#e67e22")
image_optimization = Node("Lambda (Image Opt)", shape="server", label="Image Processor", color="#16a085")
eventbridge = Node("EventBridge", shape="server", label="Event Bus", color="#e74c3c")

# Data Serving & Infrastructure
appsync_api = Node("AppSync GraphQL", shape="server", label="GraphQL API", color="#3498db")
dynamo_db = DynamoDB("DynamoDB", shape="database", label="Blog/Article Metadata", color="#2980b9")
redis_cache = ElastiCache("ElastiCache (Redis)", shape="database", label="Cache (ZSets)", color="#8e44ad")
s3_storage = S3("S3 Bucket", shape="cylinder", label="Media/Markdown Assets", color="#2ecc71")
elasticache_adapter = Node("Lambda (Adapter)", shape="server", label="Data Adapter", color="#f1c40f")
analytics_kinesis = Kinesis("Kinesis Firehose", shape="cylinder", label="Analytics Log", color="#27ae60")
pinpoint = Node("Amazon Pinpoint", shape="server", label="User Tracking", color="#9b59b6")

# Infrastructure Components
nat_gateway = NATGateway("NAT Gateway", shape="network", label="Outbound", color="#34495e")
lambda_core = AWSLambda("Lambda Core Layer", shape="server", label="Functions", color="#2ecc71")
vpc = VPC("VPC", shape="vpc", color="#34495e", label="Network")
route53 = Route53("Route53", shape="server", label="DNS", color="#ecf0f1")
ami = AWSLambda("AMI", shape="server", label="Image", color="#2ecc71")
ec2 = AWSLambda("EC2", shape="server", label="Compute", color="#2ecc71")

# Connections
# Frontend to API
Edge(client_devices, nextjs_app, label="Request")
Edge(nextjs_app, appsync_api, label="GraphQL Subscriptions/Queries")
Edge(nextjs_app, s3_storage, label="Direct Access (Optimized)")
Edge(legacy_app, appsync_api, label="GraphQL/REST")
Edge(amplify_client, appsync_api, label="DataSync")

# Infrastructure Connectivity
Edge(route53, vpc, label="DNS Resolution")
Edge(vpc, appsync_api, label="Private Access")
Edge(vpc, dynamo_db, label="Private Storage")
Edge(vpc, s3_storage, label="Private Storage")
Edge(vpc, lambda_core, label="Private Compute")
Edge(vpc, elasticache_adapter, label="Private Adapter")
Edge(vpc, step_functions, label="Private Orchestration")
Edge(vpc, image_optimization, label="Private Compute")
Edge(nat_gateway, internet, label="Outbound")
Edge(internet, client_devices, label="Public Internet")

# Ingestion Pipeline
Edge(ruby_script, step_functions, label="Trigger")
Edge(step_functions, ruby_script, label="State Machine Execution")
Edge(step_functions, eventbridge, label="Publish Event (blog_created)")
Edge(eventbridge, image_optimization, label="Trigger Image Opt")
Edge(eventbridge, appsync_api, label="Publish Updates")
Edge(ruby_script, s3_storage, label="Store Raw Markdown")
Edge(ruby_script, dynamo_db, label="Store Metadata")

# Data Serving Layer
Edge(appsync_api, dynamo_db, label="Read Metadata")
Edge(appsync_api, redis_cache, label="Read Cache")
Edge(appsync_api, elasticache_adapter, label="Resolver Adapter")
Edge(elasticache_adapter, s3_storage, label="Fetch Media from S3")
Edge(elasticache_adapter, dynamo_db, label="Fetch from DynamoDB")
Edge(appsync_api, redis_cache, label="Update Popular Lists")

# Analytics Loop
Edge(pinpoint, analytics_kinesis, label="Stream Events")
Edge(analytics_kinesis, lambda_core, label="Process Analytics")
Edge(lambda_core, redis_cache, label="Update Redis Counters")

# Diagram Setup
final_diagram = A4B("AWS News Repository Architecture", comments=["Serverless Full-Stack News Aggregation", "12-Factor App Methodology", "Event-Driven Design"])
final_diagram.add(client_devices, route53, vpc, appsync_api, dynamo_db, redis_cache, s3_storage, lambda_core, elasticache_adapter, step_functions, ruby_script, image_optimization, amplify_client, nextjs_app, legacy_app, eventbridge, analytics_kinesis, pinpoint, nat_gateway, internet)