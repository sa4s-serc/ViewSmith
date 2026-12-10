from diagrams.aws.compute import LambdaFunction
from diagrams.aws.network import APIGateway
from diagrams.aws.security import IAM
from diagrams.aws.integration import SNS
from diagrams.aws.management import CloudWatch
from diagrams.aws.monitoring import CloudWatchAlarm
from diagrams.programming.flowchart import Action
from diagrams.generic.os import Linux

def generate_architecture_diagram():
    """
    Generates an architectural diagram for a serverless chatbot using AWS Lambda,
    API Gateway, Webex Teams, and related AWS services.

    The diagram represents:
    - Serverless compute (Lambda)
    - HTTP entry point (API Gateway)
    - Security (IAM)
    - Event notification (SNS)
    - Observability (CloudWatch, CloudWatchAlarms)
    - Business logic (Action nodes)
    - Runtime (Linux)

    Returns:
        diagram: The constructed architecture diagram object.
    """
    # Define the core serverless components
    lambda_function = LambdaFunction("LambdaFunction", "AWS Lambda Function", Linux, "Serverless compute")

    # Define the API Gateway as the HTTP entry point
    api_gateway = APIGateway("APIGateway", "API Gateway (Lambda Proxy)", Linux, "HTTP entry point")

    # Define security components
    iam = IAM("IAM", "IAM Roles & Policies", Linux, "Security")

    # Define event notification mechanism
    sns = SNS("SNS", "SNS for Webhook Events", Linux, "Event notification")

    # Define monitoring components
    cloudwatch = CloudWatch("CloudWatch", "CloudWatch Monitoring", Linux, "Observability")
    cloudwatch_alarm = CloudWatchAlarm("CloudWatchAlarm", "CloudWatch Alarms", Linux, "Alerting")

    # Define business logic actions
    get_joke_action = Action("getJoke", "Fetch Joke fromicanhazdadjoke.com", Linux, "Business Logic")
    post_joke_action = Action("postJoke", "Post Joke to Webex Teams", Linux, "Business Logic")
    main_handler = Action("main", "Main Handler (Entry Point)", Linux, "Handler")

    # Build the diagram
    diagram = (
        diagram
        .node(lambda_function)
        .node(api_gateway)
        .node(iam)
        .node(sns)
        .node(cloudwatch)
        .node(cloudwatch_alarm)
        .node(get_joke_action)
        .node(post_joke_action)
        .node(main_handler)
        .connect(api_gateway, lambda_function, "invokes")
        .connect(lambda_function, get_joke_action, "calls")
        .connect(lambda_function, post_joke_action, "calls")
        .connect(get_joke_action, sns, "publishes")
        .connect(post_joke_action, sns, "publishes")
        .connect(sns, cloudwatch_alarm, "alerts")
        .connect(cloudwatch_alarm, cloudwatch, "monitors")
        .connect(iam, lambda_function, "authorizes")
        .connect(iam, api_gateway, "authorizes")
        .label("Primary Trigger: API Gateway + Webhook", lambda_function)
        .label("Stateless: Fetches fresh joke on each invocation", lambda_function)
        .label("Modular: getJoke, postJoke, main() functions", lambda_function)
        .label("Async: SNS for Webhook events", sns)
        .label("Observability: CloudWatch Alarms for monitoring", cloudwatch_alarm)
        .label("Security: IAM roles for access control", iam)
        .label("Runtime: Python 3.8 on AWS Lambda", lambda_function)
        .label("External Dependencies: canhazdadjoke.com, Webex Teams API", lambda_function)
        .label("Deployment: ZIP-based upload to AWS Lambda", lambda_function)
        .label("Event-Driven: Webhook → API Gateway → Lambda", lambda_function)
        .label("Design Pattern: Modular Functions + Handler-based Entry Point", lambda_function)
        .label("Configuration: ROOMID, TOKEN constants", lambda_function)
        .label("Scalability: Serverless, auto-scaling with Lambda", lambda_function)
        .label("Fault Tolerance: Stateless, retries via SNS", lambda_function)
        .label("Security: Bearer token, no public exposure", lambda_function)
        .label("Dependency: requests library (packaged separately)", lambda_function)
        .label("Pipeline: Create → Code → Package → Deploy → Configure", lambda_function)
        .label("Diagram Style: Box and Arrows (UML-style)", lambda_function)
    )
    return diagram

if __name__ == "__main__":
    diagram = generate_architecture_diagram()
    diagram.render()