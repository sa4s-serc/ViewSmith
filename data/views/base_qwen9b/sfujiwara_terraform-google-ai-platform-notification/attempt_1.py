from diagrams import Diagram, Container, Cloud, Service
from diagrams.aws.compute import Lambda, EC2
from diagrams.aws.storage import S3
from diagrams.gcp.ml import AIPlatform
from diagrams.gcp.ml import AIPlatformDataLabelingService
from diagrams.gcp.api import Apigee
from diagrams.onprem.monitoring import Alertmanager
from diagrams.programming.flowchart import InputOutput, Decision, Process

with Diagram("Google AI Platform Notification Pipeline", show=False):
    with Container("GCP Cloud Functions", Cloud.Google):
        function = Lambda("ai-platform-notification", "Cloud Function")
        function << Service("Python 3.8 Worker", "Google Cloud Functions")
        
    with Container("Google Cloud Pub/Sub", Cloud.Google):
        log_topic = Lambda("ai-platform-log", "Pub/Sub Topic")
        log_topic << Lambda("Input Topic", "Subscription: ai-platform-log")
        
        notification_topic = Lambda("ai-platform-notification", "Pub/Sub Topic")
        notification_topic << Lambda("Output Topic", "Subscription: ai-platform-notification")
        
    with Container("Google Cloud Logging", Cloud.Google):
        log_sink = InputOutput("Log Sink")
        log_sink << Service("Filters ml_job logs", "Terraform Managed")

    with Container("AI Platform Training Jobs", Cloud.Google):
        ai_platform = AIPlatform("AI Platform Training Job")
        ai_platform << Process("Publishes raw logs", "No native status events")

    log_sink >> function
    function >> notification_topic
    ai_platform >> log_sink
    notification_topic >> Alertmanager("Downstream Consumers", "Cloud Run / HTTP Subscribers")
    
    log_topic >> function
    function >> decision = Decision("State Detection?")
    decision << Process("Decodes & Parses JSON", "Pydantic Validation")
    decision[True] >> Process("Publish Notification", "Structured JSON Event") >> notification_topic
    decision[False] >> Process("Discard Noise", "Irrelevant Log Entry") >> log_topic