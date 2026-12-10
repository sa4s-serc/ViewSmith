from diagrams import Diagram, Cluster
from diagrams.aws.compute import Lambda
from diagrams.aws.mobile import APIGateway
from diagrams.onprem.client import User
from diagrams.onprem.network import Internet
from diagrams.saas.chat import Teams
from diagrams.onprem.analytics import Webex
from diagrams.generic.blank import Blank


with Diagram("Chatbot101 — Webex Teams Serverless Chatbot", show=False, direction=diagrams.TOP_TO_BOTTOM):

    user = User("User @Bot")
    teams = Teams("Webex Teams")
    internet = Internet("Internet")
    joke_source = Blank("icanhazdadjoke.com")
    api_gateway = APIGateway("API Gateway")
    lambda_handler = Lambda("chatbot.py main()")

    user >> "mentions bot (webhook)" >> teams
    teams >> "webhook event POST" >> api_gateway
    api_gateway >> "Lambda Proxy integration" >> lambda_handler
    lambda_handler >> "HTTP GET" >> joke_source
    joke_source >> "joke JSON" >> lambda_handler
    lambda_handler >> "postJoke(joke)" >> teams
    joke_source << "HTTP GET request" << lambda_handler