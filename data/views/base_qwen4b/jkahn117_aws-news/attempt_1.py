from diagrams import Cluster, Cloud, Node, Line, Edge, Rect, Circle
from diagrams.aws.business import A4B
from diagrams.aws.integrations import StepFunctions, AppSync, Kinesis
from diagrams.aws.database import DynamoDB, ElastiCache
from diagrams.aws.storage import S3
from diagrams.aws.compute import Lambda, Amplify
from diagrams.aws.network import Route53, VPC
from diagrams.aws.management import CloudWatchEvent
from diagrams.programming.framework import NextJs, Ruby
from diagrams.programming.language import NodeJS

# Define Nodes
frontend_cluster = Cluster("Frontend Layer", color="#2c3e50")
ingestion_cluster = Cluster("Backend Ingestion & Processing Pipeline", color="#e67e22")
data_serving_cluster = Cluster("Data Serving & Infrastructure", color="#27ae60")
analytics_cluster = Cluster("Analytics & Monitoring", color="#8e44ad")

# Frontend
nextjs_app = Node("Next.js App (next/)", style="filled", color="#3498db")
legacy_app = Node("Legacy Web App (web/)", shape="cylinder", color="#95a5a6")
amplify_client = Node("Amplify Console", shape="server", color="#1abc9c")

# Ingestion
step_functions = Node("Step Functions (LoadBlogs, ProcessBlog)", shape="diamond", color="#f39c12")
ruby_script = Node("Ruby Script (feedjira, httparty)", shape="cylinder", color="#e67e22")
eventbridge = Node("EventBridge", shape="diamond", color="#e74c3c")
image_optimization = Node("Image Optimizer Lambda", shape="server", color="#16a085")
ingestion_cluster.add(nextjs_app, legacy_app, amplify_client, step_functions, ruby_script, eventbridge, image_optimization)

# Data Serving
appsync_api = Node("AppSync GraphQL API", shape="server", color="#3498db")
dynamo_db = Node("DynamoDB (Blog/Article)", shape="database", color="#2980b9")
redis_cache = Node("ElastiCache (Redis)", shape="database", color="#8e44ad")
s3_storage = Node("S3 (Markdown/Images)", shape="cylinder", color="#2ecc71")
elasticache_adapter = Node("ElastiCache Adapter Lambda", shape="server", color="#f1c40f")
analytics_kinesis = Node("Kinesis Firehose", shape="cylinder", color="#27ae60")
pinpoint = Node("Amazon Pinpoint", shape="server", color="#9b59b6")

# Infrastructure
vpc = Node("VPC", shape="cloud", color="#34495e")
route53 = Node("Route53", shape="server", color="#ecf0f1")
cloudwatch_event = Node("CloudWatch Events (Lambda triggers)", shape="server", color="#34495e")
lambda_core = Node("Lambda Functions Layer", shape="server", color="#2ecc71")

# Analytics
pinpoint = Node("Amazon Pinpoint", shape="server", color="#9b59b6")
kinesis_firehose = Node("Kinesis Firehose", shape="cylinder", color="#27ae60")
redis_counters = Node("Redis Counters (Popular Lists)", shape="database", color="#8e44ad")

# Connections
# Frontend to API
Edge(nextjs_app, appsync_api, label="GraphQL Queries/Subscriptions")
Edge(legacy_app, appsync_api, label="GraphQL Queries/REST")
Edge(amplify_client, appsync_api, label="DataSync")

# Ingestion Pipeline
Edge(ruby_script, step_functions, label="Trigger")
Edge(step_functions, ruby_script, label="State Machine")
Edge(step_functions, eventbridge, label="Publish Event")
Edge(eventbridge, image_optimization, label="Trigger Image Opt.")
Edge(image_optimization, s3_storage, label="Upload Optimized")

# Data Serving Layer
Edge(appsync_api, dynamo_db, label="Read/Write")
Edge(appsync_api, redis_cache, label="Read Cache")
Edge(appsync_api, elasticache_adapter, label="Resolver Adapter")
Edge(elasticache_adapter, s3_storage, label="Fetch Media")
Edge(elasticache_adapter, dynamo_db, label="Fetch Metadata")
Edge(redis_cache, redis_cache, label="Update Popular Lists")

# Analytics Loop
Edge(pinpoint, kinesis_firehose, label="Stream Events")
Edge(kinesis_firehose, lambda_core, label="Process Analytics")
Edge(lambda_core, redis_cache, label="Update Redis Counters")

# Infrastructure Layer
Edge(nextjs_app, route53, label="DNS Resolution")
Edge(appsync_api, route53, label="DNS Resolution")
Edge(route53, vpc, label="Route")
Edge(vpc, lambda_core, label="Private Network")

# Legend
legend = Rect("Legend", x=10, y=300, width=300, height=100, fill_color="#ecf0f1", stroke_color="#34495e")
legend.add(NextJs("Next.js 10+")
, Ruby("Ruby (feedjira)")
, StepFunctions("Step Functions")
, AppSync("AppSync GraphQL")
, DynamoDB("DynamoDB")
, ElastiCache("ElastiCache")
, S3("S3 Storage")
, Lambda("Lambda Functions")
, CloudWatchEvent("CloudWatch Events")
, Route53("Route53")
, Pinpoint("Amazon Pinpoint")
)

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