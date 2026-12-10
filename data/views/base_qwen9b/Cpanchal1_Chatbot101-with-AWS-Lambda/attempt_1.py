from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.network import APIGateway, VPC
from diagrams.onprem.web import Nginx
from diagrams.programming.language import Python
from diagrams.programming import Microservice
from diagrams.custom import Custom
from diagrams.aws.security import IAM
from diagrams.onprem.network import Cloud
from diagrams.relational import MySQL
from diagrams import Relation

with Diagram("Serverless Chatbot Architecture", show_values=False, direction="TB", config={"show_interactions": True}):
    with Cluster("Cisco Webex Teams Environment"):
        webex_user = Custom("User", "https://cdn-icons-png.flaticon.com/512/3063/3063275.png", "User")
        webex_webhook = Custom("Webex Webhook", "https://cdn-icons-png.flaticon.com/512/2926/2926779.png", "Webex Webhook")
        webex_api = Custom("Cisco Webex Teams API", "https://cdn-icons-png.flaticon.com/512/2926/2926780.png", "Webex Teams API")
        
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

    with Cluster("Cloud Network"):
        internet = Cloud("Internet")
        vpc = VPC("VPC")
        
        internet >> api_gateway
        api_gateway >> vpc
        lambda_func >> vpc
        lambda_func >> webex_api
        webex_api >> internet

    webex_api >> api_gateway
    lambda_func >> webex_api

    Note = lambda x: x.label("POST /webhooks")
    api_gateway >> lambda_func
    lambda_func >> joke_api
    joke_api >> lambda_func
    lambda_func >> webex_api

    Note = lambda x: x.label("GET /jokes")
    Note = lambda x: x.label("POST /v1/messages")