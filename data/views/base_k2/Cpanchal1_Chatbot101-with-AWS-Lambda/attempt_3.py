from diagrams import Diagram, Cluster, Edge
from diagrams.aws.compute import Lambda
from diagrams.aws.mobile import APIGateway
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.saas.chat import Teams
from diagrams.generic.blank import Blank


with Diagram("Chatbot101 — Webex Teams Serverless Chatbot", show=False, direction="LR"):
    with Cluster("Deployment (AWS Lambda Proxy integration)"):
        user = User("User @Bot")
        teams = Teams("Webex Teams")
        api_gateway = APIGateway("API Gateway")
        lambda_handler = Lambda("chatbot.py main()")

    joke_source = Blank("icanhazdadjoke.com")
    internet = Internet("Internet")

    user >> "mentions bot (webhook)" >> teams
    teams >> "webhook event POST" >> api_gateway
    api_gateway >> "Lambda Proxy integration" >> lambda_handler
    lambda_handler >> "HTTP GET" >> joke_source
    joke_source >> "returns joke JSON" << lambda_handler
    lambda_handler >> "postJoke(joke)" >> teams
    internet >> "HTTPS" >> joke_source