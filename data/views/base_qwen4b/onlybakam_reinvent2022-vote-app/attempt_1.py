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

# Frontend
frontend = NextJs("Next.js Frontend", "client")
api_client = GraphQL("GraphQL Client", "client")
appsync_api = Appsync("AppSync API", "server")
sns_topic = SimpleNotificationServiceSnsTopic("SNS Topic", "server")
dynamodb_table = DDB("Vote Table", "server")

# Infrastructure
cdk_stack = Display("AWS CDK Stack", "server")
iam_role = IAM("IAM Roles", "server")

# Message Data
brazil_team = Display("Brazil Team", "client")
cameroon_team = Display("Cameroon Team", "client")
cheer_messages = Display("Cheer Messages (MultiLang)", "client")
vote_result = Display("Vote Result", "client")

# Pipeline Logic
pipeline_resolver = Display("Resolver Pipeline", "server")
translate_func = Display("Translate Message", "server")
persist_func = Display("Persist to DynamoDB", "server")
publish_func = Display("Publish to SNS", "server")

# Connections
frontend >> api_client
api_client >> appsync_api
appsync_api >> sns_topic
appsync_api >> dynamodb_table
appsync_api >> pipeline_resolver
pipeline_resolver >> translate_func
pipeline_resolver >> persist_func
pipeline_resolver >> publish_func
pipeline_resolver >> appsync_api

frontend >> cheer_messages
cheer_messages >> api_client
frontend >> brazil_team
frontend >> cameroon_team
brazil_team >> api_client
cameroon_team >> api_client

api_client >> vote_result
vote_result >> frontend

# Infrastructure Connections
cdk_stack >> appsync_api
cdk_stack >> sns_topic
cdk_stack >> dynamodb_table
iam_role >> appsync_api
iam_role >> dynamodb_table
iam_role >> sns_topic

# Pipes
c.add_pipe("Frontend")
c.add_pipe("Backend")
c.add_pipe("Infrastructure")
c.add_pipe("Data Flow")
c.add_pipe("Subscription Flow")
c.add_pipe("Pipeline Flow")

c.show()