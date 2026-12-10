from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.database import DynamoDB
from diagrams.aws.integration import AppSync, SNS
from diagrams.aws.ml import Translate
from diagrams.onprem.network import Internet
from diagrams.programming.language import TypeScript
from diagrams.programming.framework import NextJs
from diagrams.aws.security import IAM
from diagrams.aws.management import CloudFormation

with Diagram("Real-Time Voting Engagement Platform - Serverless Architecture", show=False, direction="TB", rankdir="TB"):
    
    with Cluster("Client & Frontend Layer", fill="lightblue", stroke_color="blue"):
        user = Internet("User (Browser)")
        next_app = NextJs("Next.js Application")
        amplify_client = EC2("AWS Amplify Client")
        state_manager = EC2("State Manager\n(Scores & Timeline)")
        
        user >> next_app >> amplify_client
        amplify_client >> state_manager
        
    with Cluster("API Gateway & Resolution Layer", fill="lightgreen", stroke_color="green"):
        appsync = AppSync("AWS AppSync\n(GraphQL Gateway)")
        api_gateway = EC2("API Gateway (Auth)\n(API Key)")
        resolver_lambda = Lambda("Pipeline Resolver\n(plusOne)")
        
        api_gateway >> appsync
        appsync >> resolver_lambda
        
    with Cluster("Backend Processing Pipeline", fill="lightyellow", stroke_color="orange"):
        sns_topic = SNS("SNS Topic\n(Event Bus)")
        dynamodb = DynamoDB("DynamoDB Table\n('messages')")
        translate_service = Translate("AWS Translate")
        
        resolver_lambda >> sns_topic
        resolver_lambda >> dynamodb
        resolver_lambda >> translate_service
        
    with Cluster("Infrastructure & DevOps", fill="lightgray", stroke_color="gray"):
        cdk_stack = CloudFormation("CDK Stack\n(IaC)")
        config_output = EC2("output.json\n(Exported Config)")
        
        cdk_stack >> config_output
        cdk_stack >> appsync
        cdk_stack >> dynamodb
        cdk_stack >> sns_topic
        cdk_stack >> translate_service
        
        codegen = EC2("graphql-codegen")
        schema = EC2("schema.graphql")
        types = EC2("generated/graphql.ts")
        
        schema >> codegen >> types
        types >> next_app

    # Data Flows
    appsync >> resolver_lambda
    translate_service << next_app  # Translated data returned to client for timeline
    
    # Styling
    user = user.replace(color="red", fill="white")
    next_app = next_app.replace(color="blue", fill="white")
    appsync = appsync.replace(color="green", fill="white")
    resolver_lambda = resolver_lambda.replace(color="orange", fill="white")