from diagrams import Cluster, Cloud, Cloud, Box, Node, Edge
from diagrams.aws.general import Internet
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import Lambda
from diagrams.aws.security import IAM
from diagrams.saas.chat import Teams
from diagrams.programming.flowchart import StartEnd
from diagrams.aws.database import DynamoDB
from diagrams.alibabacloud.security import AntiDdosBasic
from diagrams.programming.flowchart import Decision, Action, Display

# Define nodes
event_source = Node("User (Webex Room)", shape="user", color="#3366cc")
teams = Node("Cisco Webex Teams", shape="cloud", color="#0078d4")
api_gateway = Node("AWS API Gateway", shape="server", color="#00ced1")
lambda_func = Node("AWS Lambda Function", shape="server", color="#0078d4")
external_api = Node("icanhazdadjoke.com", shape="server", color="#ff7f50")
webex_api = Node("Webex Teams API", shape="server", color="#0078d4")

# Create clusters for logical grouping
event_cluster = Cluster("Event Triggering & Inbound Path")
teams.add(event_source)
teams.add(api_gateway)
teams.add(lambda_func)

data_cluster = Cluster("Data Retrieval (Get Operation)")
teams.add(external_api)

outbound_cluster = Cluster("Data Posting (Post Operation)")
teams.add(webex_api)

# Main diagram structure
main_diagram = Box(
    "Serverless Chatbot Architecture: Event-Driven Workflow",
    color="#f0f0f0",
    border_color="#333"
)

# Add clusters to main diagram
main_diagram.add(event_cluster)
main_diagram.add(data_cluster)
main_diagram.add(outbound_cluster)

# Add individual nodes that span clusters or are not in clusters
main_diagram.add(teams)
main_diagram.add(external_api)
main_diagram.add(webex_api)

# Add start and end points
main_diagram.add(StartEnd("Message Received", location=(0.5, 0.1)))
main_diagram.add(Display("Joke Posted", location=(0.5, 0.9)))

# Define edges and connections
event_source +> teams
teams +> api_gateway
api_gateway +> lambda_func
lambda_func +> external_api
external_api +> lambda_func
lambda_func +> webex_api
webex_api +> teams

# Add annotations for key architectural concepts
# Event Filter
teams.add("mentionedPeople=me", location=(0.3, 0.3))

# Security Layer
api_gateway.add("Bearer Token Auth", location=(0.5, 0.5))

# Serverless nature
lambda_func.add("Zero-Infrastructure Runtime", location=(0.5, 0.6))

# Draw connections with labels for specific flows
teams.add(Edge(event_source, teams, label="User Mentions @bot"), location=(0.2, 0.2))
teams.add(Edge(teams, api_gateway, label="Webhook URL"), location=(0.3, 0.3))
teams.add(Edge(api_gateway, lambda_func, label="Proxy Request"), location=(0.4, 0.4))
teams.add(Edge(lambda_func, external_api, label="HTTP GET"), location=(0.5, 0.5))
teams.add(Edge(external_api, lambda_func, label="JSON Response"), location=(0.5, 0.6))
teams.add(Edge(lambda_func, webex_api, label="HTTP POST"), location=(0.6, 0.7))
teams.add(Edge(webex_api, teams, label="Push to Room"), location=(0.7, 0.8))

# Add legend if needed (not explicitly required but good practice)
# main_diagram.add(Edge(), label="Data Flow")

# Finalize diagram
main_diagram.draw()