from diagrams import *
from diagrams.aws.network import APIGateway
from diagrams.aws.mobile import APIGatewayEndpoint
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import Lambda
from diagrams.aws.general import Server
from diagrams.programming.framework import Java
from diagrams.programming.framework import Dagger
from diagrams.programming.language import Java as JavaLang
from diagrams.programming.language import Python
from diagrams.aws.mobile import HTML
from diagrams.aws.network import Internet

# Define components
tweet_processor = Lambda("TweetProcessor", style="box")
get_leaderboard = Lambda("GetLeaderboard", style="box")
dynamo_db = DynamoDB("SimpleTable (JSON Doc)", style="box")
api_gateway = APIGateway("/leaderboard", style="box")
frontend = HTML("ui/leaderboard.html (Static)", style="box")
dagger_di = Dagger("Dependency Injection", style="box")
leaderboard_mgr = Java("Leaderboard Manager", style="box")
retweet_conv = Java("RetweetCountsMapConverter", style="box")
retweet_comp = Java("RetweetCountComparator", style="box")
twitter_source = End("aws-serverless-twitter-event-source", style="box")
client = End("Frontend Polling Client", style="box")
sam_template = Server("app.template.yml (SAM)", style="box")
update_guard_logic = Box("Write Guard Logic", style="box")

# Connections
# Ingestion Flow
arrow_ingest = Arrow(twitter_source, tweet_processor, label="Event Trigger (Retweet >= 1)")
arrow_filter = Arrow(tweet_processor, update_guard_logic, label="Filter (Native Retweets)")
arrow_process = Arrow(update_guard_logic, leaderboard_mgr, label="Aggregate & Serialize")

# Write Guard & Update
arrow_write = Arrow(leaderboard_mgr, dynamo_db, label="Write Guard (Optimize)")

# API Flow
arrow_read = Arrow(dynamo_db, leaderboard_mgr, label="Read Record")
arrow_handler = Arrow(leaderboard_mgr, get_leaderboard, label="Sort & Limit")
arrow_api = Arrow(get_leaderboard, api_gateway, label="JSON Response")

# Frontend Interaction
arrow_frontend = Arrow(api_gateway, frontend, label="REST (GET)")
arrow_poll = Arrow(frontend, api_gateway, label="Poll (setInterval)")

# Orchestration (SAM)
arrow_sam = Arrow(sam_template, tweet_processor, label="Provision")
arrow_sam2 = Arrow(sam_template, get_leaderboard, label="Provision")
arrow_sam3 = Arrow(sam_template, dynamo_db, label="Provision")

# Dependency Injection & Core Logic
arrow_dagger = Arrow(tweet_processor, dagger_di, label="Injects")
arrow_handler_dagger = Arrow(dagger_di, get_leaderboard, label="Injects")

# Layout
diagram = Cluster("AWS Serverless Architecture: jlhood_retweet-leaderboard")
diagram += twitter_source
diagram += tweet_processor
diagram += sam_template
diagram += get_leaderboard
diagram += api_gateway
diagram += dynamo_db
diagram += frontend
diagram += client
diagram += dagger_di
diagram += leaderboard_mgr
diagram += retweet_conv
diagram += retweet_comp
diagram += update_guard_logic

# Add arrows
diagram += arrow_ingest
diagram += arrow_filter
diagram += arrow_process
diagram += arrow_write
diagram += arrow_read
diagram += arrow_handler
diagram += arrow_api
diagram += arrow_frontend
diagram += arrow_poll
diagram += arrow_sam
diagram += arrow_sam2
diagram += arrow_sam3
diagram += arrow_dagger
diagram += arrow_handler_dagger

# External connections
diagram += Internet()

diagram.render()