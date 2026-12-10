from diagrams import Cloud, Server, Node, Edge, Box
from diagrams.aws.general import Internet
from diagrams.aws.mobile import APIGateway
from diagrams.aws.compute import Lambda
from diagrams.saas.chat import Teams
from diagrams.programming.flowchart import StartEnd, Action
from diagrams.programming.flowchart import Display
from diagrams.programming.flowchart import Decision

# Define nodes
event_source = Node("User (Webex Room)", shape="user")
webex_teams = Node("Cisco Webex Teams", shape="cloud")
api_gateway = Node("AWS API Gateway", shape="server")
lambda_func = Node("AWS Lambda Function", shape="server")
external_api = Node("icanhazdadjoke.com", shape="server")
webex_api = Node("Webex Teams API", shape="server")

# Define edges
edge_user_to_webex = Edge(event_source, webex_teams, label="User Mentions @bot", color="#0078d4", line_style="solid", direction="forward")
edge_webex_to_api_gateway = Edge(webex_teams, api_gateway, label="Webhook URL", color="#0078d4", line_style="solid", direction="forward")
edge_api_gateway_to_lambda = Edge(api_gateway, lambda_func, label="Proxy Request", color="#0078d4", line_style="solid", direction="forward")
edge_lambda_to_external_api = Edge(lambda_func, external_api, label="HTTP GET", color="#0078d4", line_style="solid", direction="forward")
edge_external_api_to_lambda = Edge(external_api, lambda_func, label="JSON Response", color="#0078d4", line_style="solid", direction="forward")
edge_lambda_to_webex_api = Edge(lambda_func, webex_api, label="HTTP POST", color="#0078d4", line_style="solid", direction="forward")
edge_webex_api_to_webex_teams = Edge(webex_api, webex_teams, label="Push to Room", color="#0078d4", line_style="solid", direction="forward")

# Create main diagram container
main_diagram = Box(
    "Serverless Chatbot Architecture: Event-Driven Workflow",
    color="#f0f0f0",
    border_color="#333"
)

# Add nodes to diagram
main_diagram.add(event_source)
main_diagram.add(webex_teams)
main_diagram.add(api_gateway)
main_diagram.add(lambda_func)
main_diagram.add(external_api)
main_diagram.add(webex_api)

# Add edges to diagram
main_diagram.add(edge_user_to_webex)
main_diagram.add(edge_webex_to_api_gateway)
main_diagram.add(edge_api_gateway_to_lambda)
main_diagram.add(edge_lambda_to_external_api)
main_diagram.add(edge_external_api_to_lambda)
main_diagram.add(edge_lambda_to_webex_api)
main_diagram.add(edge_webex_api_to_webex_teams)

# Add start and end points
main_diagram.add(StartEnd("Message Received", location=(0.1, 0.1)))
main_diagram.add(StartEnd("Joke Posted", location=(0.9, 0.9)))

# Add annotations directly on nodes
main_diagram.add(Decision("mentionedPeople=me", location=(0.4, 0.4)))
main_diagram.add(Action("Bearer Token Auth", location=(0.6, 0.4)))
main_diagram.add(Action("Zero-Infrastructure Runtime", location=(0.6, 0.6)))
main_diagram.add(Action("Zip Application Pattern", location=(0.6, 0.8)))

# Finalize diagram
main_diagram.draw()