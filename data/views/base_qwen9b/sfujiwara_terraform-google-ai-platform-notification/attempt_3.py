from diagrams import Diagram
from diagrams.gcp.compute import CloudFunctions
from diagrams.gcp.storage import CloudStorageBucket
from diagrams.gcp.pubsub import PubSubTopic
from diagrams.gcp.logging import LoggingSink
from diagrams.onprem.iac import Terraform
from diagrams.programming.flowchart import StartEnd, InputOutput, Decision, Process, Text
from diagrams.gcp.ml import AIPlatform

with Diagram("Google AI Platform Notification Pipeline", show=False, directions="TB"):
    # 1. Source: AI Platform Jobs
    with Cluster("Event Source", Cloud.Google):
        ai_platform_job = AIPlatform("Google AI Platform Training Job")
        raw_logs = Process("Generates Raw Logs", format="JSON/Text")
        
    # 2. Infrastructure: Terraform Management
    with Cluster("Infrastructure as Code (IaC)", Cloud.Google):
        terraform_main = Terraform("main.tf")
        terraform_sink = LoggingSink("Log Sink Configuration")
        terraform_sink.set_label("Filters: ml_job resources")
        
    # 3. Ingestion Layer: Pub/Sub Input
    with Cluster("Log Ingestion", Cloud.Google):
        ingestion_topic = PubSubTopic("ai-platform-log", "Ingestion Topic")
        
    # 4. Processing Layer: Cloud Function
    with Cluster("Processing Layer", Cloud.Google):
        gcs_bucket = CloudStorageBucket("functions-source", "Source Archive")
        cloud_function = CloudFunctions("ai-platform-notification", "Cloud Function")
        cloud_function.set_label("Python 3.8 Worker")
        
        # Internal Function Logic
        pydantic_validation = Process("Pydantic Validation", "Data Contract Enforcement")
        state_detection = Process("State Detection", "QUEUED/SUCCEEDED/FAILED/CANCELLED")
        message_builder = Process("Payload Construction", "JSON Notification")
        
    # 5. Distribution Layer: Pub/Sub Output
    with Cluster("Notification Distribution", Cloud.Google):
        notification_topic = PubSubTopic("ai-platform-notification", "Distribution Topic")
        
    # 6. Consumers
    with Cluster("Downstream Consumers", Microservice):
        consumers = Microservice("Downstream Services", "Cloud Run / HTTP Subscribers")

    # Connections & Flow
    # AI Platform generates logs
    ai_platform_job >> raw_logs
    
    # Terraform manages the sink that filters logs to the topic
    terraform_main >> terraform_sink
    terraform_sink >> ingestion_topic
    
    # Logs flow to the ingestion topic
    raw_logs >> ingestion_topic
    
    # Cloud Function is triggered by the topic
    ingestion_topic >> cloud_function
    
    # Inside the function: Source from GCS, Validate, Detect State, Build Message
    cloud_function >> pydantic_validation
    pydantic_validation >> state_detection
    
    # Decision Logic: Filter Noise vs Process Event
    with Subgraph("State Detection Logic"):
        decision_node = Decision("Job State Detected?", "YES", "NO")
        state_detection >> decision_node
        
        # False Path: Discard Noise
        discard_noise = Process("Discard Irrelevant Log", "Filter Noise")
        decision_node.false_edge >> discard_noise >> ingestion_topic  # Re-inject or drop (conceptually filtered out)
        
        # True Path: Build and Publish
        decision_node.true_edge >> message_builder
        message_builder >> notification_topic
        
    # Notification flows to consumers
    notification_topic >> consumers

    # Metadata Annotations
    ai_platform_job[Note("Native Service")]
    terraform_main[Note("Declarative Management")]
    cloud_function[Note("Serverless Event Processor")]
    pydantic_validation[Note("Schema Validation")]
    notification_topic[Note("Structured Events")]
    consumers[Note("Reacting to Events")]