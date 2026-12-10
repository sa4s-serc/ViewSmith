from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda
from diagrams.aws.network import APIGateway, VPC
from diagrams.aws.mobile import APIGatewayEndpoint
from diagrams.custom import Custom
from diagrams.programming.language import Python
from diagrams.programming import Microservice
from diagrams.aws.security import IAM
from diagrams.onprem.network import Cloud
from diagrams.generic.network import Internet

with Diagram("Serverless Chatbot Architecture - Event Driven", show_value=False, direction="TB", config={"show_interactions": True}):
    with Cluster("Event Source: Cisco Webex Teams"):
        webex_user = Custom("User", "https://cdn-icons-png.flaticon.com/512/3063/3063275.png", "User")
        webex_webhook = Custom("Webhook Listener", "https://cdn-icons-png.flaticon.com/512/2926/2926779.png", "Webex Webhook")
        webex_api = Custom("Cisco Webex Teams API", "https://cdn-icons-png.flaticon.com/512/2926/2926780.png", "Webex API")
        
        webex_user >> webex_webhook
        webex_webhook >> webex_api

    with Cluster("AWS Cloud Infrastructure"):
        api_gateway = APIGateway("API Gateway")
        lambda_func = Lambda("chatbot.py")
        iam_role = IAM("IAM Role")
        
        api_gateway >> lambda_func
        iam_role >> api_gateway
        iam_role >> lambda_func

    with Cluster("External Data Sources"):
        joke_api = Custom("icanhazdadjoke.com", "https://cdn-icons-png.flaticon.com/512/1403/1403518.png", "Joke API")
        
        lambda_func >> joke_api
        joke_api >> lambda_func

    with Cluster("Network Layer"):
        internet = Cloud("Internet")
        vpc = VPC("VPC")
        
        internet >> api_gateway
        api_gateway >> vpc
        lambda_func >> vpc
        lambda_func >> webex_api
        webex_api >> internet

    webex_api >> api_gateway
    lambda_func >> webex_api

    # Labels for interactions
    api_gateway >> lambda_func
    lambda_func >> joke_api
    joke_api >> lambda_func
    lambda_func >> webex_api