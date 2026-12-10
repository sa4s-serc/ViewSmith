from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, LambdaFunction
from diagrams.aws.analytics import CloudwatchEventTimeBased
from diagrams.aws.integration import StepFunctions, Eventbridge
from diagrams.aws.security import Cognito, KMS
from diagrams.aws.database import Dynamodb, DynamodbTable
from diagrams.aws.storage import S3
from diagrams.elastic.elasticsearch import Elasticsearch, Kibana
from diagrams.onprem.network import Internet
from diagrams.onprem.client import User
from diagrams.onprem.general import Computer
from diagrams.onprem.server import Server
from diagrams.generic.blank import Blank
from diagrams.aws.management import Cloudformation
from diagrams.aws.general import InternetAlt1

with Diagram("UBC-CIC Student Connect App - Deployment & Integration Architecture",
             filename="student_connect_app.png", direction="LR", outformat="png", show=False):

    # ============================ USERS / CLIENTS ============================
    user = User("UBC Student")

    # ============================ FRONTEND DEPLOYMENT ============================
    with Cluster("Frontend Deployment (AWS Amplify Console)"):
        frontend_web = Server("Student Connect App\nReact.js PWA\nRedux + Thunk State Management")

    # ============================ AUTHENTICATION ============================
    with Cluster("Authentication & Identity (AWS Cognito)"):
        cognito = Cognito("AWS Cognito\nEmail/Password Auth\nUBC Federated Login\n(Feature Flag: REACT_APP_ENABLE_FEDERATE_LOGIN)")
        cognito_kms = KMS("Cognito KMS\n(Custom Lambda: cognito_user_creator.py)")

    # ============================ BACKEND DEPLOYMENT ============================
    with Cluster("Backend Deployment (AWS SAM + CloudFormation - template.yaml)"):

        # Orchestration
        step_functions = StepFunctions("Step Functions State Machine\n(Content Aggregation Orchestrator)")

        # Data sources (external to AWS cloud abstraction)
        with Cluster("UBCO External Web Sources"):
            ubco_events = Internet("UBCO Events API")
            ubco_news = Internet("UBCO News RSS")
            ubco_blog = Internet("Student Life Blog API")
            ubco_athletics = Internet("UBCO Heat RSS")
            ubco_clubs = Internet("AllUBCOClubs.json (Curated)")

        # Scraper Lambda functions (fan-out via Step Functions)
        scraper_cluster = Cluster("Content Scraper Lambdas (Lambda Fan-out via Step Functions)")

        # CloudWatch schedule triggers the state machine
        with Cluster("Scheduling (CloudWatch Time-based Rules)"):

            # Six scraper Lambdas
            get_events_data = LambdaFunction("get_events_data\nSource: UBCO Events API\nStorage: EventsTable\n(TTL expiry)")
            get_news_data = LambdaFunction("get_news_data\nSource: UBCO News RSS\nStorage: NewsTable\n(TTL expiry)")
            get_blog_data = LambdaFunction("get_blog_data\nSource: Student Life Blog API\nStorage: BlogsTable\n(TTL expiry)")
            get_athletics_news_data = LambdaFunction("get_athletics_news_data\nSource: UBCO Heat RSS\nStorage: AthleticsNewsTable\n(TTL expiry)")
            get_club_data = LambdaFunction("get_club_data\nSource: AllUBCOClubs.json\nStorage: ClubsTable\n(TTL expiry)")
            es_hasher = LambdaFunction("es_hasher\nSync DynamoDB <-> Elasticsearch\nStorage: ESHashTable\n(MD5 content hashing)")

            get_es_documents = LambdaFunction("get_es_documents\nES _more_like_this queries\nPref string -> ES index\nHTML cleaned via HtmlTagCleaner.js")

            # Data stores
            dynamodb_cluster = Cluster("DynamoDB (via Amplify GraphQL API)")
            dynamodb_cluster.add(get_events_data, get_news_data, get_blog_data,
                                 get_athletics_news_data, get_club_data, es_hasher)
            events_table = DynamodbTable("EventsTable")
            news_table = DynamodbTable("NewsTable")
            blogs_table = DynamodbTable("BlogsTable")
            athletics_table = DynamodbTable("AthleticsNewsTable")
            clubs_table = DynamodbTable("ClubsTable")
            es_hash_table = DynamodbTable("ESHashTable")
            user_preference = DynamodbTable("userPreference Table\n(Stores survey tags)")

            dynamodb_cluster.add(events_table, news_table, blogs_table,
                                 athletics_table, clubs_table, es_hash_table, user_preference)

            # ES domain
            es_domain = Elasticsearch("ES Domain\nKibana admin user pre-created via Cognito\n(Custom Lambda: cognito_user_creator.py)")

            # S3 data lake
            s3_archive = S3("S3 Data Lake\n(archive of items)")

            # SSM parameter store timestamps
            ssm_timestamps = Blank("SSM Parameter Store\n*QueryTime timestamps")

            # Orchestration flow
            cloudwatch_rule = CloudwatchEventTimeBased("CloudWatch Time-based Rule\n(triggers Step Functions)")

            # ============================ DATA FLOW CONNECTORS ============================
            # Scheduling -> orchestration
            cloudwatch_rule >> step_functions

            # Orchestrator -> scrapers
            step_functions >> get_events_data
            step_functions >> get_news_data
            step_functions >> get_blog_data
            step_functions >> get_athletics_news_data
            step_functions >> get_club_data

            # Scrapers -> external sources
            get_events_data << ubco_events
            get_news_data << ubco_news
            get_blog_data << ubco_blog
            get_athletics_news_data << ubco_athletics
            get_club_data << ubco_clubs

            # Scrapers -> SSM timestamps
            get_events_data << ssm_timestamps
            get_news_data << ssm_timestamps
            get_blog_data << ssm_timestamps
            get_athletics_news_data << ssm_timestamps
            get_club_data << ssm_timestamps

            # Scrapers -> DynamoDB tables
            get_events_data >> events_table
            get_news_data >> news_table
            get_blog_data >> blogs_table
            get_athletics_news_data >> athletics_table
            get_club_data >> clubs_table

            # Scrapers -> S3 archive
            get_events_data >> s3_archive
            get_news_data >> s3_archive
            get_blog_data >> s3_archive
            get_athletics_news_data >> s3_archive
            get_club_data >> s3_archive

            # es_hasher reconciles DynamoDB <-> ES
            es_hasher << events_table
            es_hasher << news_table
            es_hasher << blogs_table
            es_hasher << athletics_table
            es_hasher << clubs_table
            es_hasher << es_hash_table
            es_hasher >> es_domain

            # get_es_documents queries ES
            get_es_documents << es_domain

            # userPreference table holds survey tags
            user_preference << user

            # ============================ IDENTITY / AUTH FLOW ============================
            user >> frontend_web
            frontend_web >> cognito
            cognito << cognito_kms

            # Frontend -> backend data access
            frontend_web >> get_es_documents
            frontend_web << dynamodb_cluster
            frontend_web << get_es_documents

            # Amplify GraphQL API (fronted by Lambda) for saved items
            frontend_web >> dynamodb_cluster

        # ============================ INFRASTRUCTURE / DEPLOYMENT ============================
        cloudformation = Cloudformation("AWS SAM / CloudFormation\n(template.yaml)\nProvisioning: ES Domain, DynamoDB Tables,\nCognito, Step Functions, Lambda IAM Roles\n(lambda-dynamodb-policy.json + makePolicy.py)")

    # Deployment flow
    cloudformation >> step_functions
    cloudformation >> cognito
    cloudformation >> dynamodb_cluster
    cloudformation >> es_domain
    cloudformation >> frontend_web