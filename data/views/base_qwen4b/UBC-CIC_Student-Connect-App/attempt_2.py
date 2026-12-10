from diagrams.aws.general import Client
from diagrams.aws.mobile import Amplify
from diagrams.aws.security import Cognito
from diagrams.aws.management import Cloudwatch
from diagrams.aws.management import CloudwatchEventTimeBased
from diagrams.aws.security import IAM
from diagrams.aws.database import DynamoDB
from diagrams.aws.database import DynamoDBStreams
from diagrams.aws.analytics import Elasticsearch
from diagrams.aws.storage import S3
from diagrams.aws.network import AmplifyAppSync
from diagrams.programming.framework import React
from diagrams.programming.language import Javascript
from diagrams.aws.compute import Lambda
from diagrams.aws.management import CloudFormation
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Process

# Create the diagram
diagram = Diagram("UBC-CIC Student-Connect App Architecture", shape="cloud", label="Serverless & Cloud-Native Architecture")

# --- Client Layer ---
client_app = Client("React Frontend")
amplify_hosting = Amplify("AWS Amplify (Hosting)")

# --- Authentication & Identity ---
auth_layer = Cognito("AWS Cognito")
iam_layer = IAM("IAM Roles")
user_data_store = DynamoDB("DynamoDB (User Data)")

# --- API Layer ---
graphql_api = AmplifyAppSync("AppSync GraphQL API")
gateway = CloudwatchEventTimeBased("CloudWatch Event Scheduler")

# --- Compute Layer (Lambda) ---
ingestion_lambda = Lambda("get_events_data.py")
ingestion_lambda2 = Lambda("get_news_data.py")
synchronization_lambda = Lambda("es_hasher.py")
search_lambda = Lambda("get_es_documents.py")
orchestration_lambda = Lambda("orchestration.py")

# --- Data Layer ---
structured_data = DynamoDB("DynamoDB (Structured Data)")
document_hash = DynamoDB("DynamoDB (Document Hash Table)")
search_index = Elasticsearch("Amazon Elasticsearch")
data_lake = S3("S3 (Data Lake & Logs)")

# --- Connections ---

# Client to Hosting/CDN
client_app >> amplify_hosting

# Hosting to Auth
amplify_hosting >> auth_layer

# Auth to User Data
auth_layer >> user_data_store

# Auth to API (Implicit in Amplify flow, but explicit connection)
auth_layer >> graphql_api

# Client to API
client_app >> graphql_api

# API to Search (For recommendations)
graphql_api >> search_index

# Client to User Data (For saved items/profile)
client_app >> user_data_store

# API to User Data (For saved items/profile)
graphql_api >> user_data_store

# --- Ingestion Phase ---
# Scheduler to Ingestion Lambda
gateway >> ingestion_lambda
gateway >> ingestion_lambda2

# Ingestion Lambda to Data Lake (Raw data)
ingestion_lambda >> data_lake
ingestion_lambda2 >> data_lake

# Data Lake to Structured Data (Processing)
data_lake >> structured_data

# --- Synchronization Phase (The Delta Mechanism) ---
# Scheduler to Synchronization Lambda
gateway >> synchronization_lambda

# Synchronization Lambda reads from Structured Data
synchronization_lambda >> structured_data

# Synchronization Lambda reads from Hash Table
synchronization_lambda >> document_hash

# Synchronization Lambda writes to Search Index (Delta sync)
synchronization_lambda >> search_index

# Synchronization Lambda writes logs to S3
synchronization_lambda >> data_lake

# --- Search Phase ---
# Search Lambda reads from Hash Table
search_lambda >> document_hash

# Search Lambda reads from Search Index
search_lambda >> search_index

# Search Lambda writes to Data Lake (Error logs)
search_lambda >> data_lake

# Search Lambda returns to API
search_lambda >> graphql_api

# --- Orchestration & Infrastructure ---
# CloudFormation manages IAM and Cognito
CloudFormation >> auth_layer
CloudFormation >> iam_layer
CloudFormation >> user_data_store
CloudFormation >> structured_data
CloudFormation >> document_hash
CloudFormation >> search_index
CloudFormation >> data_lake

# CloudFormation manages Lambda
CloudFormation >> ingestion_lambda
CloudFormation >> synchronization_lambda
CloudFormation >> search_lambda
CloudFormation >> orchestration_lambda

# Monitoring
Cloudwatch >> ingestion_lambda
Cloudwatch >> synchronization_lambda
Cloudwatch >> search_lambda
Cloudwatch >> graphql_api

# Display
diagram << StartEnd << "Data Ingestion & Sync Workflow" >>
diagram << StartEnd << "Search & Recommendation Workflow" >>