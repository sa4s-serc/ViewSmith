from diagrams import Diagram, Cluster
from diagrams.aws.storage import S3
from diagrams.aws.compute import Lambda
from diagrams.aws.network import APIGateway
from diagrams.aws.integration import SQS, Kinesis
from diagrams.aws.database import DynamoDB
from diagrams.aws.caching import ElastiCache
from diagrams.aws.security import IAM
from diagrams.programming.language import Scala
from diagrams.aws.network import Internet

with Diagram("Sakura MK I: Serverless BIN Lookup Architecture", show_owner=True, direction="TB"):
    
    # External Environment
    internet = Internet(style="rounded")

    # Cluster for Data Ingestion
    with Cluster("1. Data Ingestion"):
        s3_bucket = S3("S3 Bucket\n(Uploading CSV)")
        csv_reader = Lambda("sakura-csv-reader\n(Scala Logic)\nTrigger: S3 PutObject")
        sqs_queue = SQS("SQS Queue\n(Decoupling)")
        
        # Ingestion Flow
        s3_bucket.r[sqs_queue]
        sqs_queue.l[csv_reader]
        
        s3_bucket.style(color="lightgrey", fill="white")
        csv_reader.style(color="darkgreen", fill="white", fontname="monospace")
        sqs_queue.style(color="orange", fill="white")

    # Cluster for Processing & Storage
    with Cluster("2. Processing & Storage"):
        binb_consumer = Lambda("sakura-bindb-consumer\n(Scala Logic)\nRole: ETL & Write")
        dynamodb = DynamoDB("DynamoDB\n(BIN Records)")
        redis_cache = ElastiCache("ElastiCache\n(Planned Optimization)")
        
        # Processing Flow
        sqs_queue.r[binb_consumer]
        binb_consumer.r[dynamodb]
        
        # Planned Cache Layer
        dynamodb.l[redis_cache]
        
        binb_consumer.style(color="darkgreen", fill="white", fontname="monospace")
        dynamodb.style(color="darkblue", fill="white")
        redis_cache.style(color="lightblue", fill="white", shape="cyl")

    # Cluster for API & Security
    with Cluster("3. API & Security Layer"):
        api_gw = APIGateway("API Gateway\n(Routing)")
        auth_lamb = Lambda("sakura-custom-auth\n(Scala Logic)\nRole: Authorizer")
        api_lamb = Lambda("sakura-api-gw\n(Scala Logic)\nRole: Lookup Logic")
        
        # API Flow
        internet.r[api_gw]
        api_gw.l[auth_lamb]
        api_gw.l[api_lamb]
        
        # Cache Interaction for API
        api_lamb.r[redis_cache]
        api_lamb.r[dynamodb]
        
        api_gw.style(color="red", fill="white", fontname="monospace")
        auth_lamb.style(color="purple", fill="white", fontname="monospace")
        api_lamb.style(color="purple", fill="white", fontname="monospace")

    # Security & Governance
    with Cluster("4. Security & Governance"):
        iam_policy = IAM("IAM Policy\n(Static Permissions)")
        # Visual representation of IAM governing the Lambdas
        iam_policy.r[csv_reader]
        iam_policy.r[binb_consumer]
        iam_policy.r[api_lamb]
        iam_policy.r[auth_lamb]
        
        iam_policy.style(color="darkred", fill="white", fontname="monospace")

    # Styling
    internet.style(shape="ellipse", fill="white", color="black")
    
    # Annotations for Data Flow
    sqs_queue.label("Async Message Queue")
    redis_cache.label("Redis Cache")
    dynamodb.label("NoSQL DB")