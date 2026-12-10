from diagrams.mingrammer.google import gcp
from diagrams.aws.generation import S3
from diagrams.programming.general import Function, Document, Process

# Define components based on the repository analysis
log_sink = gcp.LogSink("Log Sink")
log_topic = gcp.PubSub("Log Topic")
notification_topic = gcp.PubSub("Notification Topic")
cloud_function = gcp.CloudFunction("Cloud Function")
gcs_bucket = S3("functions.zip")
logging_code = Document("functions/main.py")
data_model = Document("functions/data.py")
logger_code = Document("functions/_logging.py")
test_assets = Document("functions/data/")
terraform_config = Document("main.tf")

# Define connections based on the metadata
# Infrastructure Layer
gcs_bucket ~ cloud_function
terraform_config ~ gcs_bucket

# Logging Pipeline
log_sink ~ log_topic
log_topic ~ cloud_function

# Event Processing
cloud_function ~ notification_topic
logging_code ~ cloud_function
data_model ~ cloud_function
logger_code ~ cloud_function

# Notification and Testing
test_assets ~ cloud_function
notification_topic ~ logging_code

# Configuration and CI/CD
terraform_config ~ test_assets

# Render the diagram
log_sink >> log_topic >> cloud_function >> notification_topic
log_sink >> cloud_function
cloud_function >> logging_code
cloud_function >> notification_topic
gcs_bucket >> cloud_function
terraform_config >> gcs_bucket
test_assets >> cloud_function
logging_code >> cloud_function
data_model >> cloud_function
logger_code >> cloud_function