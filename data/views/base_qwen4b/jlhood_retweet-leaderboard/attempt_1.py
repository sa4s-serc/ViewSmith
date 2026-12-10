from diagrams import Cluster, Cloud, Server, Box, End, Arrow
from diagrams.aws.general import Client, Server as AWS_Server, Cloud as AWS_Cloud
from diagrams.aws.network import APIGateway, APIGatewayEndpoint, Route53
from diagrams.aws.compute import Lambda, LambdaFunction, EC2
from diagrams.aws.mobile import Amplify
from diagrams.aws.database import DynamoDB, DocumentDB
from diagrams.aws.migration import SAM
from diagrams.aws.security import IAM
from diagrams.programming.framework import Java
from diagrams.programming.framework import Kotlin
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Python
from diagrams.programming.flowchart import StartEnd, Decision, Process, Display
from diagrams.aws.general import Internet

# Define components based on the architectural summary
# Backend Logic
tweet_processor = Lambda("TweetProcessor")
get_leaderboard = Lambda("GetLeaderboard")
leaderboard_record = Box("Leaderboard Record (DynamoDB Item)")

# Infrastructure
aws_sam = Server("AWS SAM (app.template.yml)")
dynamo_db = DynamoDB("SimpleTable (DynamoDB)")
api_gateway = APIGateway("/leaderboard")
frontend = Amplify("ui/leaderboard.html")

# Data Sources & Consumers
twitter_event = End("aws-serverless-twitter-event-source")
client = Client("Frontend Dashboard")

# Connectors and Styles
# AWS SAM orchestrates the functions
sam_orchestrator = Arrow("aws_sam", "tweet_processor", label="Orchestration")
sam_orchestrator2 = Arrow("aws_sam", "get_leaderboard", label="Orchestration")

# Event Source triggers TweetProcessor
event_trigger = Arrow("twitter_event", "tweet_processor", label="Trigger (Retweets >= 1)")

# TweetProcessor updates DynamoDB
update_trigger = Arrow("tweet_processor", "dynamo_db", label="Write Guard Update")

# GetLeaderboard reads from DynamoDB
read_trigger = Arrow("dynamo_db", "get_leaderboard", label="Read")

# GetLeaderboard responds to API Gateway
api_response = Arrow("get_leaderboard", "api_gateway", label="JSON Payload")

# API Gateway serves Frontend
api_frontend = Arrow("api_gateway", "frontend", label="REST API")

# Frontend polls API
frontend_poll = Arrow("frontend", "api_gateway", label="Poll (setInterval)")

# Frontend displays data
display_data = Arrow("frontend", "client", label="Display")

# Internet access
internet = Internet()

# Layout and final diagram
# Using a Cluster to group AWS resources
aws_cluster = Cluster("AWS Cloud Infrastructure", [
    tweet_processor, get_leaderboard, leaderboard_record, aws_sam, dynamo_db, api_gateway, frontend, twitter_event, client
])

# Building the diagram
diagram = AWS_Cloud("Serverless Social Media Analytics Dashboard\njlhood_retweet-leaderboard")

# Add components
diagram += aws_cluster

# Add connections
diagram += sam_orchestrator
diagram += sam_orchestrator2
diagram += event_trigger
diagram += update_trigger
diagram += read_trigger
diagram += api_response
diagram += api_frontend
diagram += frontend_poll
diagram += display_data
diagram += internet

# Save diagram
diagram.render()