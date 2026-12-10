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
from diagrams.aws.network import APIGateway
from diagrams.aws.network import ELB
from diagrams.programming.framework import React
from diagrams.programming.framework import GraphQL
from diagrams.programming.language import Python
from diagrams.aws.management import CloudFormation
from diagrams.k8s.controlplane import K8S
from diagrams.aws.database import DB
from diagrams.generic.os import CentOS
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import Process
```

```python
# Define the Architecture Diagram
app = Diagram("UBC-CIC Student Connect - Serverless Architecture", shape="cloud")

# --- Client Side ---
app << Client << "React App (Client)" >>
app << Client << "AWS Amplify (Frontend Hosting)" >>

# --- Authentication & Identity ---
app << Cognito << "AWS Cognito (Auth)" >>
app << IAM << "IAM Roles & Policies" >>
app << DB << "DynamoDB (User Data)" >>

# --- API Layer ---
app << APIGateway << "Amplify AppSync (GraphQL API)" >>
app << ELB << "Application Load Balancer" >>

# --- Backend Processing (Lambda) ---
app << Python << "AWS Lambda (Python 3.8)" >>
app << Python << "AWS Lambda (Python 3.8)" >>
app << Python << "AWS Lambda (Python 3.8)" >>
app << Python << "AWS Lambda (Python 3.8)" >>
app << Python << "AWS Lambda (Python 3.8)" >>
app << Python << "AWS Lambda (Python 3.8)" >>

# --- Data Storage ---
app << DynamoDB << "DynamoDB (Structured Data)" >>
app << DynamoDB << "DynamoDB (Document Hash Table)" >>
app << Elasticsearch << "Amazon Elasticsearch (Search)" >>
app << S3 << "S3 (Data Lake & Logs)" >>

# --- Infrastructure & Orchestration ---
app << CloudFormation << "CloudFormation/SAM" >>
app << CloudwatchEventTimeBased << "CloudWatch Scheduled Events" >>

# --- Internal Connections (Lambda Functions) ---
# Ingestion Functions
app << Process >> "get_events_data.py"
app << Process >> "get_news_data.py"
app << Process >> "get_blog_data.py"
app << Process >> "get_athletics_news_data.py"
app << Process >> "get_club_data.py"

# Synchronization Functions
app << Process >> "es_hasher.py"
app << Process >> "get_es_documents.py"

# --- Data Flow Connections ---

# Client to Auth
app << Amplify >> Cognito
app << Amplify >> APIGateway

# Auth to Data
app << Cognito >> DynamoDB

# Frontend to API
app << React >> APIGateway
app << React >> DynamoDB

# API to Backend (Lambda)
app << APIGateway >> Amazon Lambda
app << APIGateway >> Amazon Lambda
app << APIGateway >> Amazon Lambda

# Lambda Functions to Data
app << Python >> DynamoDB
app << Python >> DynamoDB
app << Python >> Elasticsearch
app << Python >> S3

# Lambda Functions to Other Lambda (Ingestion Logic)
app << Python >> Python
app << Python >> Python
app << Python >> Python

# Synchronization Logic
app << Python >> DynamoDB
app << Python >> Elasticsearch
app << Python >> S3

# Orchestration
app << CloudwatchEventTimeBased >> Amazon Lambda
app << CloudFormation >> Amazon Lambda
app << CloudFormation >> Elasticsearch
app << CloudFormation >> DynamoDB