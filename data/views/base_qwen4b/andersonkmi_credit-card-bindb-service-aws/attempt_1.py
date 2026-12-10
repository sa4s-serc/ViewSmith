from diagrams import Cluster, Cloud, Diagram, Node, Link
from diagrams.aws.general import Client
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.network import SQS
from diagrams.aws.database import DynamoDB
from diagrams.aws.security import IAM
from diagrams.generic.inmemory import Redis
from diagrams.aws.network import API

diagram = Diagram("Sakura MKI Credit Card Bin Binding Service", show=False)

# Define Components
index_repo = Node("sakura-mk-i-credit-card-bindb-service-aws", shape="rect", style="rounded")
csv_reader = Node("sakura-csv-reader-aws-lambda", shape="cloud", label="Lambda Function")
consumer = Node("sakura-bindb-consumer-aws-lambda", shape="cloud", label="Lambda Function")
api_gw = Node("sakura-api-gw-aws-lambda", shape="cloud", label="Lambda Function")
auth = Node("sakura-custom-auth-aws-lambda", shape="cloud", label="Lambda Function")
s3_storage = Node("AWS S3", shape="cloud", label="S3 Bucket")
sqs_queue = Node("AWS SQS", shape="cloud", label="Message Queue")
dynamo_store = Node("AWS DynamoDB", shape="database", label="DynamoDB Table")
cache_rd = Node("ElastiCache (Redis)", shape="memory", label="Redis Cache")

# Layout
# Top row: Index and S3
diagram += index_repo
diagram += s3_storage

# Middle row: Ingestion (S3 -> S3 -> Reader -> SQS -> Consumer)
diagram += csv_reader
diagram += sqs_queue
diagram += consumer

# Bottom row: API, Auth, Storage, Cache
diagram += auth
diagram += api_gw
diagram += dynamo_store
diagram += cache_rd

# Connections and Data Flow
# 1. Index links to Repos (Conceptual, using Client or just text)
# 2. S3 triggers CSV Reader
diagram += Link(s3_storage, csv_reader, label="File Upload / Event")

# 3. CSV Reader publishes to SQS
diagram += Link(csv_reader, sqs_queue, label="Publish Records")

# 4. Consumer polls SQS and writes to DynamoDB (Read-Optimized future: Redis)
diagram += Link(sqs_queue, consumer, label="Poll & Acknowledge")
diagram += Link(consumer, dynamo_store, label="Write Bin Data")
diagram += Link(consumer, cache_rd, label="Read-Optimized Strategy (Planned)", style="dashed", color="gray")

# 5. API Gateway uses Custom Auth
diagram += Link(api_gw, auth, label="Lambda Authorizer")
diagram += Link(api_gw, Client, label="HTTP Requests", style="dotted")

# 6. API Gateway returns data (potentially from Cache or DynamoDB)
diagram += Link(api_gw, dynamo_store, label="Source of Truth")
diagram += Link(api_gw, cache_rd, label="Cache Hit (Optimized)")

diagram.write_png()