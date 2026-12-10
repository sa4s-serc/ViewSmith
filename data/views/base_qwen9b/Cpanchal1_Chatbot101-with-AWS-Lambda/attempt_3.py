from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda
from diagrams.aws.network import APIGateway
from diagrams.aws.identity import IAM
from diagrams.custom import Custom
from diagrams.programming.language import Python

with Diagram(
    "Serverless Chatbot Architecture",
    show_value=False,
    direction="TB",
    config={"show_interactions": True}
):
    with Cluster("Event Source: Cisco Webex Teams"):
        user = Custom("User", "https://cdn-icons-png.flaticon.com/512/3063/3063275.png", "User")
        webhook = Custom("Webhook Listener", "https://cdn-icons-png.flaticon.com/512/2926/2926779.png", "Webex Webhook")
        filter_logic = Custom("Filter: mentionedPeople=me", "https://cdn-icons-png.flaticon.com/512/2926/2926780.png", "Filter")
        
        user >> webhook
        webhook >> filter_logic

    with Cluster("AWS Cloud Infrastructure"):
        api_gateway = APIGateway("API Gateway")
        lambda_func = Lambda("chatbot.py")
        lambda_python = Python("Logic") >> lambda_func
        iam_role = IAM("IAM Role (Assume)")
        
        api_gateway >> lambda_func
        iam_role >> api_gateway
        iam_role >> lambda_func

    with Cluster("External Data Sources"):
        joke_api = Custom("icanhazdadjoke.com", "https://cdn-icons-png.flaticon.com/512/1403/1403518.png", "Joke API")
        
        lambda_func >> joke_api
        joke_api >> lambda_func

    with Cluster("Response Delivery"):
        webex_out = Custom("Cisco Webex Teams API", "https://cdn-icons-png.flaticon.com/512/2926/2926780.png", "Webex API")
        
        lambda_func >> webex_out
        webex_out >> user

    webex_api = webex_out
    lambda_func >> webex_api