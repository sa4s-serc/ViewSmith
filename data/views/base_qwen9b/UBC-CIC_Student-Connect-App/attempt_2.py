from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.database import DynamoDB as DynamoDBDB
from diagrams.aws.search import Elasticsearch
from diagrams.aws.storage import S3
from diagrams.aws.security import Cognito
from diagrams.aws.network import APIGateway
from diagrams.programming.framework import React
from diagrams.programming.language import Python
from diagrams.aws.management import CloudFormation

with Diagram("UBCO Student Engagement Platform - Architecture View", show=False, direction="TB"):
    
    # Client Layer
    with Cluster("Client Layer"):
        User = Node("Student User", shape='box')
        ReactApp = Node("React PWA\n(Redux, Amplify)", shape='box')
        SurveyWizard = Node("Survey Wizard", shape='box', color='lightblue')
    
    # API Gateway & Auth
    with Cluster("Access & Auth"):
        Cognito = Cognito("Cognito\n(Pool/Client)")
        API = APIGateway("API Gateway\n(REST/GraphQL)")
    
    # Backend Compute (Serverless)
    with Cluster("Serverless Backend"):
        IngestionGroup = Cluster("Data Ingestion Pipeline")
        with IngestionGroup:
            GetNews = Lambda("Lambda: get_news_data")
            GetEvents = Lambda("Lambda: get_events_data")
            GetClubs = Lambda("Lambda: get_clubs_data")
            
            StreamHandler = Lambda("Lambda: document_stream_handler")
            Hasher = Lambda("Lambda: es_hasher")
            Recommender = Lambda("Lambda: get_es_documents")
            
            InitKibana = Lambda("Lambda: cognito_user_creator")
        
        DataLake = S3("S3 Data Lake\n(Raw Data/Error Logs)")
    
    # Data Storage Layer
    with Cluster("Data Storage Layer"):
        DynamoDB = DynamoDBDB("DynamoDB\n(Source of Truth)")
        ES = Elasticsearch("Amazon Elasticsearch\n(Recommendation Engine)")
        
        with Cluster("DynamoDB Tables"):
            ItemsTable = Node("Item Content Table", color='lightgreen')
            UsersTable = Node("Users/Preferences Table", color='lightgreen')
            StreamsTable = Node("DynamoDB Streams", shape='cylinder', color='lightyellow')
    
    # Logic Flow
    with Cluster("Data Flow & Logic"):
        FetchLogic = Node("Fetch & Parse\n(HTML Clean, Date Norm)")
        SyncLogic = Node("Hash Comparison\n(Consistency Check)")
        MLAlg = Node("ML Algorithm\n(More-Like-This)")
    
    # Connections
    # User to Frontend
    User -- "Uses" --> ReactApp
    
    # Frontend to Auth/API
    ReactApp -- "Auth (Cognito)" --> Cognito
    ReactApp -- "API Calls (GraphQL/REST)" --> API
    
    # API to Backend Logic
    API -- "Triggers" --> IngestionGroup
    API -- "Triggers" --> Recommender
    API -- "Triggers" --> StreamHandler
    
    # Ingestion Pipeline
    GetNews -- "Polls RSS/API" --> FetchLogic
    GetEvents -- "Polls RSS/API" --> FetchLogic
    GetClubs -- "Loads JSON/Scraps" --> FetchLogic
    
    FetchLogic -- "Stores Raw" --> DataLake
    FetchLogic -- "Stores Cleaned" --> DynamoDB
    
    # Stream Handling
    DynamoDB -- "Emits Changes" --> StreamsTable
    StreamsTable -- "Triggers" --> StreamHandler
    StreamHandler -- "Syncs Data" --> ES
    
    # Hashing/Consistency
    DynamoDB -- "Sync Logic" --> Hasher
    Hasher -- "Compares Hashes" --> ES
    
    # Recommendation
    Recommender -- "Queries Tags" --> UsersTable
    Recommender -- "Executes ML" --> MLAlg
    MLAlg -- "Searches" --> ES
    ES -- "Returns Feed" --> Recommender
    
    # Data Access
    API -- "Reads/Writes" --> DynamoDB
    API -- "Reads" --> ES
    
    # Initialization
    InitKibana -- "Creates User" --> Cognito