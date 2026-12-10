from diagrams import Diagram, Node, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.network import APIGateway
from diagrams.aws.database import DynamoDB
from diagrams.aws.sqs import SQS
from diagrams.aws.kinesis import Kinesis
from diagrams.aws.storage import S3
from diagrams.aws.security import CustomAuth

with Diagram("Credit Card Bind B Service - AWS", show=False, gap=0.5):
    # Define nodes
    csv_s3 = Node("S3 (CSV Files)", fillcolor="#90CAF9", color="#1565C0")
    csv_reader = Node("CSV Reader Lambda", fillcolor="#FFCDD2", color="#C62828")
    sqs_kinesis = Node("SQS / Kinesis Queue", fillcolor="#C8E6C9", color="#2E7D32")
    bind_b_consumer = Node("Sakura Bind B Consumer Lambda", fillcolor="#E1BEE7", color="#6A1B9A")
    dynamodb = Node("DynamoDB (BinDB)", fillcolor="#B3E5FC", color="#0277BD")
    api_gateway = Node("API Gateway", fillcolor="#FFE0B2", color="#E65100")
    custom_auth = Node("Custom Auth Lambda", fillcolor="#B2DFDB", color="#00695C")

    # Define edges (data flow)
    Edge(csv_s3, csv_reader)
    Edge(csv_reader, sqs_kinesis)
    Edge(sqs_kinesis, bind_b_consumer)
    Edge(bind_b_consumer, dynamodb)
    Edge(sqs_kinesis, api_gateway)
    Edge(api_gateway, custom_auth)
    Edge(custom_auth, sqs_kinesis)

    # Annotations for context
    csv_s3.add("Uploads CSV files")
    csv_reader.add("Reads and splits CSV")
    sqs_kinesis.add("Event-driven ingestion")
    bind_b_consumer.add("Processes and stores")
    dynamodb.add("Persistent storage")
    api_gateway.add("REST API endpoint")
    custom_auth.add("Custom authorization")

    # Layout
    with Diagram("Credit Card Bind B Service - AWS", show=False):
        pass

    # Render the diagram
    Diagram(
        "Credit Card Bind B Service",
        show=False,
        nodes=[
            csv_s3, csv_reader, sqs_kinesis, bind_b_consumer, dynamodb, api_gateway, custom_auth
        ],
        edges=[
            Edge(csv_s3, csv_reader),
            Edge(csv_reader, sqs_kinesis),
            Edge(sqs_kinesis, bind_b_consumer),
            Edge(bind_b_consumer, dynamodb),
            Edge(sqs_kinesis, api_gateway),
            Edge(api_gateway, custom_auth),
            Edge(custom_auth, sqs_kinesis),
        ],
        node_attr=({"fillcolor": lambda n: {"S3 (CSV Files)": "#90CAF9", "CSV Reader Lambda": "#FFCDD2", "SQS / Kinesis Queue": "#C8E6C9", "Sakura Bind B Consumer Lambda": "#E1BEE7", "DynamoDB (BinDB)": "#B3E5FC", "API Gateway": "#FFE0B2", "Custom Auth Lambda": "#B2DFDB"}[n.name]}),
        edge_attr=({"stroke": lambda e: {"S3->CSV Reader": "#1565C0", "CSV Reader->SQS/Kinesis": "#2E7D32", "SQS/Kinesis->Bind B Consumer": "#6A1B9A", "Bind B Consumer->DynamoDB": "#0277BD", "SQS/Kinesis->API Gateway": "#E65100", "API Gateway->Custom Auth": "#00695C", "Custom Auth->SQS/Kinesis": "#00695C"}[f"{e.source.name}->{e.target.name}"]}),
        # Additional styling
        style="filled",
        bgcolor="#f5f5f5",
        title="Credit Card Bind B Service - AWS Architecture",
        title_fontsize=20,
        title_color="#333333",
        title_fontweight="bold",
        legend=True,
        legend_location="bottom",
        legend_fontsize=10,
        legend_fontcolor="#555555",
    )