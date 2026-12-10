from diagrams import Diagram, Node, Link
from diagrams.aws.general import Client
from diagrams.aws.compute import Lambda
from diagrams.aws.storage import S3
from diagrams.aws.network import SQS
from diagrams.aws.database import DynamoDB
from diagrams.aws.network import APIGateway
from diagrams.aws.security import IAM

diagram = Diagram("Sakura MKI Credit Card Bin Binding Service", show=False)

# Define Components
index_repo = Node("sakura-mk-i-credit-card-bindb-service-aws", shape="rect", style="dashed")
csv_reader = Node("sakura-csv-reader-aws-lambda", shape="Lambda")
consumer = Node("sakura-bindb-consumer-aws-lambda", shape="Lambda")
api_gw = Node("sakura-api-gw-aws-lambda", shape="Lambda")
auth = Node("sakura-custom-auth-aws-lambda", shape="Lambda")
s3_storage = Node("AWS S3", shape="S3")
sqs_queue = Node("AWS SQS", shape="SQS")
dynamo_store = Node("AWS DynamoDB", shape="DynamoDB")
cache_rd = Node("ElastiCache (Redis)", shape="memory")

# Layout and Connections
# Data Ingestion Pipeline
diagram += Link(s3_storage, csv_reader, label="File Upload / Event")
diagram += Link(csv_reader, sqs_queue, label="Publish Records")
diagram += Link(sqs_queue, consumer, label="Poll & Acknowledge")
diagram += Link(consumer, dynamo_store, label="Write Bin Data")

# API Layer & Security
diagram += Link(api_gw, auth, label="Lambda Authorizer")
diagram += Link(api_gw, Client, label="HTTP Requests", style="dotted")
diagram += Link(api_gw, dynamo_store, label="Source of Truth")
diagram += Link(api_gw, cache_rd, label="Cache Hit (Optimized)", style="dashed", color="gray")
diagram += Link(auth, api_gw, label="Validation", style="dashed", color="blue")

# Future Migration Path
diagram += Link(dynamo_store, cache_rd, label="Migration Strategy (Read-Optimized)", style="dotted", color="orange")

# Visual Grouping (Conceptual)
# We can't use Cluster directly in the latest API easily for grouping nodes visually without specific container nodes,
# but we can rely on the layout order and labels to imply the structure.
# Index repo is the master spec.

diagram.write_png()