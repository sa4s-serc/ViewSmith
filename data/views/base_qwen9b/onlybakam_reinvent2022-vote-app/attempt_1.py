from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.database import DynamoDB
from diagrams.aws.integration import AppSync, SNS, AlexaForBusiness
from diagrams.aws.ml import Translate
from diagrams.onprem.network import Internet
from diagrams.programming.language import TypeScript
from diagrams.programming.framework import NextJs
from diagrams.aws.security import IAM
from diagrams.aws.management import CloudFormation
from diagrams import Box

with Diagram("Real-Time Voting Engagement Platform Architecture", show=False):
    
    with Cluster("Frontend Layer (Client-Side)":
        browser = Internet(client="Browser Client")
        # Representing the Next.js application logic
        frontend_app = NextJs("Next.js App")
        state_mgmt = EC2("State Management\n(Score & Timeline)")
        graphql_client = EC2("GraphQL Client\n(AWS Amplify)")
        
        browser >> frontend_app >> state_mgmt >> graphql_client
    )
    
    with Cluster("API Gateway & Resolution Layer":
        app_sync = AppSync("AWS AppSync")
        # Auth Layer
        iam_auth = IAM("IAM\n(API Key Auth)")
        
        # The core pipeline resolver logic
        resolver_pipeline = Lambda("Pipeline Resolver")
        
        # Connecting client to API
        graphql_client << app_sync
        iam_auth >> app_sync
    )
    
    with Cluster("Backend Data Processing Pipeline":
        # Step 1: Publish to SNS
        sns_publisher = SNS("SNS Publisher")
        # Step 2: Persist to DynamoDB
        dynamo_db = DynamoDB("DynamoDB Table\n('messages')")
        # Step 3: Translate Service
        aws_translate = Translate("AWS Translate")
        
        # Pipeline Flow
        resolver_pipeline >> sns_publisher >> dynamo_db >> aws_translate
    )
    
    # Data Flow from API to Backend Steps
    app_sync >> resolver_pipeline
    
    # Feedback Loop: Translated data goes back to client for Timeline
    aws_translate << graphql_client
    
    # Infrastructure Layer
    with Cluster("Infrastructure as Code"):
        cdk_stack = CloudFormation("CDK Stack")
        output_json = EC2("output.json\n(Exported Config)")
        
        cdk_stack >> output_json
        cdk_stack >> app_sync
        cdk_stack >> dynamo_db
        cdk_stack >> sns_publisher
        cdk_stack >> aws_translate
        
        # Code Generation
        codegen = EC2("graphql-codegen")
        schema_def = EC2("schema.graphql")
        generated_types = EC2("generated/graphql.ts")
        
        schema_def >> codegen >> generated_types
        generated_types >> frontend_app

with Box("Data Flow Highlights", fill="gray", stroke_color="blue", title_color="blue") as flow_box:
    flow_box = None # Placeholder to visually separate flow logic if needed, but Diagram structure above handles it.