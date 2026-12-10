from diagrams.mingrammer.google import gcp
from diagrams.aws.general import Cloud
from diagrams.programming.general import Process, Document, DataStore, Storage

# Define components based on the repository analysis
# Infrastructure Layer
gcs_bucket = Storage("functions.zip")
cloud_function = gcp.CloudFunction("Cloud Function")
log_sink = gcp.LogSink("Log Sink")
log_topic = gcp.PubSub("Log Topic")
notification_topic = gcp.PubSub("Notification Topic")

# Application Logic Layer
function_code = Document("functions/main.py")
data_model = Document("functions/data.py")
logger_code = Document("functions/_logging.py")

# External Services
cloud_logging = Cloud("Cloud Logging")

# Define connections based on the metadata
# Infrastructure Layer
gcs_bucket >> cloud_function
log_sink >> log_topic
log_sink >> cloud_function

# Logging Pipeline
cloud_logging >> log_sink
log_topic >> cloud_function

# Event Processing
cloud_function >> notification_topic
cloud_function >> data_model
cloud_function >> logger_code
cloud_function >> function_code

# CI/CD and Data
terraform_config = Document("main.tf")
terraform_config >> gcs_bucket
test_assets = Document("functions/data/")
test_assets >> cloud_function

# Configuration and CI/CD
terraform_config >> cloud_function
test_assets >> data_model

# Render the diagram
log_sink >> log_topic >> cloud_function >> notification_topic
log_sink >> cloud_function
cloud_logging >> log_sink
cloud_function >> data_model
cloud_function >> logger_code
cloud_function >> function_code
gcs_bucket >> cloud_function
terraform_config >> gcs_bucket
terraform_config >> cloud_function
test_assets >> cloud_function
test_assets >> data_model