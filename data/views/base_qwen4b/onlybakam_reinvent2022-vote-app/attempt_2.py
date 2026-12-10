from diagrams import CL
from diagrams.aws.mobile import Amplify
from diagrams.aws.network import CloudFront
from diagrams.aws.network import CloudFrontDownloadDistribution
from diagrams.aws.network import CloudFrontEdgeLocation
from diagrams.aws.network import CloudFrontStreamingDistribution
from diagrams.aws.integration import Appsync
from diagrams.aws.database import Dynamodb
from diagrams.aws.database import DDB
from diagrams.aws.integration import SimpleNotificationServiceSnsTopic
from diagrams.aws.general import Internet
from diagrams.aws.security import IAM
from diagrams.programming.framework import NextJs
from diagrams.programming.framework import GraphQL
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.flowchart import Or

c = CL("Serverless Real-Time Voting Architecture", "client-server", "A4")

# Frontend Layer
frontend = NextJs("Next.js Frontend", "client")
api_client = GraphQL("GraphQL Client", "client")
user_ui = Display("User UI (Vote/Score)", "client")

# Infrastructure Layer
appsync_api = Appsync("AppSync API", "server")
cdk_stack = Display("AWS CDK Stack", "server")
iam_role = IAM("IAM Roles", "server")

# Data & Messaging Layer
sns_topic = SimpleNotificationServiceSnsTopic("SNS Topic", "server")
dynamodb_table = DDB("Vote Table", "server")

# Business Logic (Pipeline)
pipeline_resolver = Display("Resolver Pipeline", "server")
translate_func = Display("Translate Message", "server")
persist_func = Display("Persist to DynamoDB", "server")
publish_func = Display("Publish to SNS", "server")

# Connections
# Frontend to Backend
frontend >> api_client
api_client >> appsync_api

# Backend to Data/Messaging
appsync_api >> sns_topic
appsync_api >> dynamodb_table
appsync_api >> pipeline_resolver

# Pipeline Logic Flow
pipeline_resolver >> translate_func
pipeline_resolver >> persist_func
pipeline_resolver >> publish_func

# Subscription Feedback Loop
sns_topic >> appsync_api # Pipeline result triggers subscription
appsync_api >> api_client

# Infrastructure Dependencies
cdk_stack >> appsync_api
cdk_stack >> sns_topic
cdk_stack >> dynamodb_table
iam_role >> appsync_api
iam_role >> dynamodb_table
iam_role >> sns_topic

# Pipes
c.add_pipe("Frontend Layer")
c.add_pipe("Backend Layer")
c.add_pipe("Data & Messaging Layer")
c.add_pipe("Business Logic Pipeline")

c.show()