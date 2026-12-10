from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.database import Dynamodb
from diagrams.aws.integration import Appsync, Sns
from diagrams.aws.ml import Translate
from diagrams.onprem.network import Internet
from diagrams.programming.language import TypeScript
from diagrams.programming.framework import NextJs
from diagrams.aws.security import IAM
from diagrams.aws.management import Cloudformation

# Define the diagram with serverless focus
with Diagram("Real-Time Voting Engagement Platform - Serverless Architecture", show=False, direction="TB", rankdir="TB"):
    
    # Client Layer
    with Cluster("Client & Frontend Layer", fill="lightblue", stroke_color="blue"):
        user = Internet("User (Browser)")
        next_app = NextJs("Next.js Application")
        amplify_client = Lambda("AWS Amplify Client")
        state_manager = EC2("State Manager\n(Scores & Timeline)")
        
        user >> next_app >> amplify_client
        amplify_client >> state_manager
        
    # API Gateway Layer
    with Cluster("API Gateway & Resolution Layer", fill="lightgreen", stroke_color="green"):
        appsync = Appsync("AWS AppSync\n(GraphQL Gateway)")
        api_auth = IAM("API Gateway (Auth)\n(API Key)")
        resolver_lambda = Lambda("Pipeline Resolver\n(plusOne)")
        
        api_auth >> appsync
        appsync >> resolver_lambda
        
    # Backend Processing Pipeline
    with Cluster("Backend Processing Pipeline", fill="lightyellow", stroke_color="orange"):
        sns_topic = Sns("SNS Topic\n(Event Bus)")
        dynamodb_table = Dynamodb("DynamoDB Table\n('messages')")
        translate_service = Translate("AWS Translate")
        
        resolver_lambda >> sns_topic
        resolver_lambda >> dynamodb_table
        resolver_lambda >> translate_service
        
    # Infrastructure & DevOps
    with Cluster("Infrastructure & DevOps", fill="lightgray", stroke_color="gray"):
        cdk_stack = Cloudformation("CDK Stack\n(IaC)")
        config_output = EC2("output.json\n(Exported Config)")
        
        cdk_stack >> config_output
        cdk_stack >> appsync
        cdk_stack >> dynamodb_table
        cdk_stack >> sns_topic
        cdk_stack >> translate_service
        
        codegen = EC2("graphql-codegen")
        schema = EC2("schema.graphql")
        types = EC2("generated/graphql.ts")
        
        schema >> codegen >> types
        types >> next_app

    # Data Flows & Feedback
    # User casts vote
    user >> "Cast Vote (Mutation)" >> amplify_client
    amplify_client >> "Query/Subscribe" >> appsync
    
    # Translation Result returns to client for timeline
    translate_service << "Return Translated Data" >> next_app
    
    # Styling
    user = user.replace(color="red", fill="white")
    next_app = next_app.replace(color="blue", fill="white")
    appsync = appsync.replace(color="green", fill="white")
    resolver_lambda = resolver_lambda.replace(color="orange", fill="white")