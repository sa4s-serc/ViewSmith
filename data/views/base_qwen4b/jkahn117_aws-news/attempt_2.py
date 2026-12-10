from diagrams.aws.general import Cloud
from diagrams.aws.integrations import StepFunctions, AppSync, Kinesis
from diagrams.aws.database import DynamoDB, ElastiCache
from diagrams.aws.storage import S3
from diagrams.aws.compute import Lambda, Amplify
from diagrams.aws.network import Route53, VPC, NATGateway
from diagrams.aws.management import CloudWatchEvent
from diagrams.programming.framework import NextJs, Ruby
from diagrams.programming.language import NodeJS

# Define Nodes
# Frontend Layer
nextjs_app = Node("Next.js App (next/)", shape="server", label="Frontend", color="#3498db")
legacy_app = Node("Legacy Web App (web/)", shape="server", label="Legacy", color="#95a5a6")
amplify_client = Node("Amplify Console", shape="server", label="Sync", color="#1abc9c")
dns = Node("Route53", shape="server", label="DNS", color="#ecf0f1")
vpc = VPC("VPC", shape="vpc", color="#34495e", label="Network")

# Backend Ingestion & Processing Pipeline
step_functions = StepFunctions("State Machine", shape="process", label="Orchestration", color="#f39c12")
ruby_script = Node("Ruby Script (feedjira)", shape="cylinder", label="RSS Parser", color="#e67e22")
eventbridge = Node("EventBridge", shape="server", label="Event Bus", color="#e74c3c")
image_optimization = Node("Lambda (Image Opt)", shape="server", label="Image Processor", color="#16a085")

# Data Serving & Infrastructure
appsync_api = Node("AppSync GraphQL", shape="server", label="API Gateway", color="#3498db")
dynamo_db = DynamoDB("DynamoDB", shape="database", label="Blog/Article", color="#2980b9")
redis_cache = ElastiCache("ElastiCache (Redis)", shape="database", label="Cache", color="#8e44ad")
s3_storage = S3("S3 Bucket", shape="cylinder", label="Media/Markdown", color="#2ecc71")
elasticache_adapter = Node("Lambda (Adapter)", shape="server", label="Data Adapter", color="#f1c40f")
analytics_kinesis = Kinesis("Kinesis Firehose", shape="cylinder", label="Analytics Log", color="#27ae60")
pinpoint = Node("Amazon Pinpoint", shape="server", label="User Tracking", color="#9b59b6")

# Infrastructure Components
nat_gateway = NATGateway("NAT Gateway", shape="network", label="Outbound", color="#34495e")
lambda_core = Lambda("Lambda Core Layer", shape="server", label="Functions", color="#2ecc71")

# Connections
# Frontend to API
Edge(nextjs_app, appsync_api, label="GraphQL Subscriptions/Queries")
Edge(legacy_app, appsync_api, label="GraphQL/REST")
Edge(amplify_client, appsync_api, label="DataSync")
Edge(dns, vpc, label="DNS Resolution")
Edge(vpc, appsync_api, label="Private Access")

# Ingestion Pipeline
Edge(ruby_script, step_functions, label="Trigger")
Edge(step_functions, ruby_script, label="State Machine Execution")
Edge(step_functions, eventbridge, label="Publish Event (blog_created)")
Edge(eventbridge, image_optimization, label="Trigger Image Opt")
Edge(eventbridge, appsync_api, label="Publish Updates")
Edge(image_optimization, s3_storage, label="Upload Optimized Images")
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
Edge(vpc, lambda_core, label="Private Compute")
Edge(vpc, dynamo_db, label="Private Storage")
Edge(vpc, s3_storage, label="Private Storage")

# Legend
legend = Rect("Legend", x=10, y=300, width=300, height=120, fill_color="#ecf0f1", stroke_color="#34495e")
legend.add(NextJs("Next.js 10+")
, Ruby("Ruby (feedjira)")
, StepFunctions("Step Functions")
, AppSync("AppSync GraphQL")
, DynamoDB("DynamoDB")
, ElastiCache("ElastiCache")
, S3("S3 Storage")
, Lambda("Lambda Functions")
, Kinesis("Kinesis Firehose")
)

# Diagram Setup
final_diagram = A4B("AWS News Repository Architecture", comments=["Serverless Full-Stack News Aggregation", "12-Factor App Methodology", "Event-Driven Design"])
final_diagram.add(frontend_cluster, ingestion_cluster, data_serving_cluster, analytics_cluster, legend, vpc)

# Add connections between clusters (conceptual flow)
final_diagram.add(nextjs_app, step_functions, label="Ingestion Trigger")
final_diagram.add(ruby_script, s3_storage, label="Data Storage")
final_diagram.add(appsync_api, redis_cache, label="High-Pattern Cache")
final_diagram.add(kinesis_firehose, redis_cache, label="Analytics Feedback")

# Style adjustments for clarity
final_diagram.style("Frontend Layer", color="#3498db")
final_diagram.style("Backend Ingestion", color="#e67e22")
final_diagram.style("Data Serving", color="#27ae60")
final_diagram.style("Analytics", color="#8e44ad")
final_diagram.style("Infrastructure", color="#34495e")

final_diagram.draw("aws_news_architecture.png")