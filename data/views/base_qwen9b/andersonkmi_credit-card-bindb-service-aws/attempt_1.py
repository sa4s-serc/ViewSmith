from diagrams import Diagram, Cluster
from diagrams.aws.storage import S3, DynamoDB
from diagrams.aws.compute import Lambda
from diagrams.aws.network import APIGateway
from diagrams.aws.integration import SQS
from diagrams.aws.database import ElastiCache
from diagrams.aws.security import IAM
from diagrams.programming.language import Scala

with Diagram("Sakura MK I: Serverless BIN Lookup Architecture", show_owner=True):
    with Cluster("Data Ingestion Pipeline"):
        s3_bucket = S3("S3 Bucket")
        csv_reader = Lambda("sakura-csv-reader\n(Scala)")
        sqs_queue = SQS("SQS Queue")

        s3_bucket >> csv_reader >> sqs_queue

    with Cluster("Processing & Storage"):
        binb_consumer = Lambda("sakura-bindb-consumer\n(Scala)")
        dynamodb = DynamoDB("DynamoDB\nBIN Records")
        redis_cache = ElastiCache("ElastiCache\n(Planned)")

        sqs_queue >> binb_consumer >> dynamodb
        redis_cache << dynamodb

    with Cluster("API Layer"):
        api_gw = APIGateway("API Gateway")
        auth_lamb = Lambda("sakura-custom-auth\n(Scala)")
        api_lamb = Lambda("sakura-api-gw\n(Scala)")

        internet = "Internet"

    with Cluster("Security & Access Control"):
        iam_policy = IAM("IAM Policy\n(Static)")
        auth_lamb << api_gw
        api_lamb << api_gw
        dynamodb << api_lamb
        redis_cache << api_lamb

    internet >> api_gw
    api_gw >> auth_lamb
    api_gw >> api_lamb

    # Styling for clarity
    s3_bucket.style(color="grey")
    sqs_queue.style(color="orange")
    dynamodb.style(color="darkblue")
    redis_cache.style(color="lightblue", fill="white")
    csv_reader.style(color="darkgreen")
    binb_consumer.style(color="darkgreen")
    api_gw.style(color="red")
    auth_lamb.style(color="purple")
    api_lamb.style(color="purple")
    csv_reader.label("Scala Logic")
    binb_consumer.label("Scala Logic")