from diagrams import Cluster, Box, End, Arrow, Internet
from diagrams.aws.network import APIGateway
from diagrams.aws.mobile import APIGatewayEndpoint
from diagrams.aws.database import DynamoDB
from diagrams.aws.compute import Lambda
from diagrams.aws.general import Server
from diagrams.programming.framework import Java
from diagrams.programming.framework import Dagger
from diagrams.programming.language import Java as JavaLang

# Define components
tweet_processor = Lambda("TweetProcessor")
get_leaderboard = Lambda("GetLeaderboard")
dynamo_db = DynamoDB("SimpleTable (JSON Doc)")
api_gateway = APIGateway("/leaderboard")
frontend = Box("ui/leaderboard.html (Static)")
dagger_di = Dagger("Dependency Injection")
leaderboard_mgr = Box("Leaderboard Logic")
retweet_conv = Box("Gson Converter")
retweet_comp = Box("Comparator")
twitter_source = End("aws-serverless-twitter-event-source")
client = End("Frontend Polling Client")
sam_template = Server("app.template.yml (SAM)")

# Connections
# Ingestion
arrow_ingest = Arrow(twitter_source, tweet_processor, label="Event Trigger (Retweet >= 1)")

# Processing Logic Flow
arrow_dagger = Arrow(tweet_processor, dagger_di, label="Injects")
arrow_processor = Arrow(tweet_processor, leaderboard_mgr, label="Process & Filter")
arrow_converter = Arrow(leaderboard_mgr, retweet_conv, label="Serialize Map")

# Write Guard & Update
arrow_write = Arrow(retweet_conv, dynamo_db, label="Write Guard (Optimize)")

# API Flow
arrow_read = Arrow(dynamo_db, leaderboard_mgr, label="Read")
arrow_handler = Arrow(leaderboard_mgr, get_leaderboard, label="Sort & Limit")
arrow_api = Arrow(get_leaderboard, api_gateway, label="JSON Response")

# Frontend Interaction
arrow_frontend = Arrow(api_gateway, frontend, label="REST (GET)")
arrow_poll = Arrow(frontend, api_gateway, label="Poll (setInterval)")

# Orchestration
arrow_sam = Arrow(sam_template, tweet_processor, label="Provision")
arrow_sam2 = Arrow(sam_template, get_leaderboard, label="Provision")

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

# Add arrows
diagram += arrow_ingest
diagram += arrow_dagger
diagram += arrow_processor
diagram += arrow_converter
diagram += arrow_write
diagram += arrow_read
diagram += arrow_handler
diagram += arrow_api
diagram += arrow_frontend
diagram += arrow_poll
diagram += arrow_sam
diagram += arrow_sam2
diagram += Internet()

diagram.render()