from diagrams import Diagram, Component, Node, Edge
from diagrams.aws.mobile import Mobile, APIGateway, APIGatewayEndpoint
from diagrams.aws.compute import EC2, ELB, EC2ContainerService
from diagrams.aws.storage import S3
from diagrams.aws.security import IAM
from diagrams.programming.framework import Flask
from diagrams.onprem.queue import Kafka
from diagrams.gcp.ml import AIPlatform
from diagrams.azure.compute import AKS
from diagrams.azure.identity import ManagedIdentities
from diagrams.aws.database import DynamoDB
from diagrams.aws.ml import TensorFlowOnAWS
from diagrams.aws.network import VPC
from diagrams.generic.os import Android
from diagrams.programming.flowchart import DataFlow
from diagrams.ibm.applications import Microservice
from diagrams.aws.integration import SNS
from diagrams.azure.network import VirtualNetwork

with Diagram("Graphrec Architecture", show=False, bgcolor="#1a1a2e", node_attr={
    "style": "filled",
    "fillcolor": "#16213e",
    "color": "#0f3460",
    "fontsize": "12",
}, edge_attr={"style": "bold", "color": "#e94560"}) as d:

    # Mobile Client
    mobile = Component(Mobile("Mobile App"), color="#e94560")
    api_gateway = APIGateway("API Gateway", color="#0f3460")
    api_gateway_endpoint = APIGatewayEndpoint("Upload Endpoint", color="#0f3460")

    # Backend Services
    flask_app = Component(Flask("Flask Server"), color="#0f3460")
    model_server = Component(AIPlatform("Model Server"), color="#0f3460")
    model_storage = Component(S3("Model Storage", color="#e94560"))
    classifier = Component(EC2ContainerService("Classifier", color="#0f3460"))
    image_storage = Component(S3("Image Storage", color="#e94560"))
    kafka_queue = Node(Kafka("Message Queue", color="#e94560"))
    dynamodb = Component(DynamoDB("Database", color="#0f3460"))
    iam = IAM("IAM", color="#0f3460")

    # Network
    vpc = Component(VPC("VPC", color="#e94560"))
    alb = Component(ELB("Load Balancer", color="#e94560"))
    kms = Component(IAM("KMS", color="#0f3460"))

    # Devices and Components
    camera = Component(Android("Camera Device", color="#e94560"))
    surface_overlay = Component(Android("Surface Overlay", color="#e94560"))

    # Arrows / Connections
    d.edge(mobile, api_gateway)
    d.edge(api_gateway, api_gateway_endpoint)
    d.edge(api_gateway_endpoint, flask_app)
    d.edge(flask_app, model_server)
    d.edge(model_server, classifier)
    d.edge(classifier, dynamodb)
    d.edge(classifier, kafka_queue)
    d.edge(kafka_queue, image_storage)
    d.edge(image_storage, flask_app)
    d.edge(flask_app, model_storage)
    d.edge(api_gateway, alb)
    d.edge(alb, flask_app)
    d.edge(mobile, camera)
    d.edge(camera, surface_overlay)
    d.edge(surface_overlay, mobile)

    # Legend
    d.edge(alb, flask_app, label="Traffic", style="dashed")
    d.edge(mobile, flask_app, label="Upload", style="dashed")
    d.edge(flask_app, model_server, label="Inference", style="dashed")
    d.edge(model_server, classifier, label="Model Load", style="dashed")

    # Annotations for key architectural points
    d.edge(flask_app, model_server, label="REST API", style="bold")
    d.edge(model_server, classifier, label="TensorFlow Inference", style="bold")
    d.edge(classifier, dynamodb, label="Results", style="bold")