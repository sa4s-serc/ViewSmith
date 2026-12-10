from diagrams import Diagram, Container, Cloud, Application, Microservice, Service
from diagrams.gcp.compute import CloudFunctions, ContainerOptimizedOS
from diagrams.gcp.storage import CloudStorageBucket
from diagrams.gcp.pubsub import PubSubTopic
from diagrams.gcp.logging import LoggingSink
from diagrams.onprem.iac import Terraform
from diagrams.programming.flowchart import StartEnd, InputOutput, Decision, Process

with Diagram("Google AI Platform Notification Pipeline", show=False, directions="TB"):
    with Container("Event Source", Cloud.Google):
        start_job = StartEnd("AI Platform Job Starts")
        log_generation = Process("Generates Raw Logs", "ml_job logs")
        
    with Container("Terraform Infrastructure as Code", Cloud.Google):
        terraform_plan = Terraform("main.tf")
        log_sink = LoggingSink("Log Sink")
        log_sink << Service("Filters ml_job logs", "Terraform Managed")
        
    with Container("Log Ingestion Layer", Cloud.Google):
        ingestion_topic = PubSubTopic("ai-platform-log", "Input Topic")
        
    with Container("Processing Layer", Cloud.Google):
        cloud_function = CloudFunctions("ai-platform-notification", "Cloud Function")
        cloud_function << Service("Python 3.8 Worker", "Google Cloud Functions")
        with Container("Function Dependencies", Cloud.Google):
            gcs_bucket = CloudStorageBucket("functions-source", "GCS Artifact Store")
            pydantic_data = Process("Pydantic Validation", "Data Contract Enforcement")
            
    with Container("Notification Distribution", Cloud.Google):
        notification_topic = PubSubTopic("ai-platform-notification", "Output Topic")
        
    with Container("Downstream Consumers", Microservice):
        consumers = Microservice("Downstream Services", "Cloud Run / HTTP Subscribers")

    # Workflow Connections
    start_job >> log_generation
    log_generation >> log_sink
    log_sink >> ingestion_topic
    ingestion_topic >> cloud_function
    cloud_function >> pydantic_data
    pydantic_data >> Decision("State Detection?", "QUEUED/SUCCEEDED/FAILED/CANCELLED")
    
    # True Path: Publish Notification
    decision_true = Process("Publish Structured Event", "JSON Payload")
    cloud_function >> decision_true
    decision_true >> notification_topic
    notification_topic >> consumers
    
    # False Path: Discard Noise
    decision_false = Process("Discard Irrelevant Logs", "Filter Noise")
    decision_false >> ingestion_topic

    # Metadata Annotations
    log_sink[Note("IaC: Terraform")]
    cloud_function[Note("Source: GCS Bucket")]
    notification_topic[Note("Output: Structured JSON")]
    consumers[Note("Consumers: Cloud Run, HTTP")]