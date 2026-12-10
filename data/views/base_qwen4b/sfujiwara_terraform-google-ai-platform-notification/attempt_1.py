from diagrams.mingrammer.google import gcp
from diagrams.mingrammer.google import gcp as gcp_aws
from diagrams.programming.general import Server
from diagrams.programming.general import Document

gcp_aws.PubSub("Log Topic") ~ Server("Google Cloud Logging")
gcp_aws.LogSink("Log Sink") ~ gcp_aws.PubSub("Log Topic")
gcp_aws.LogSink("Log Sink") ~ gcp_aws.PubSub("Notification Topic")
gcp_aws.CloudFunction("Cloud Function") ~ gcp_aws.PubSub("Log Topic")
gcp_aws.CloudFunction("Cloud Function") ~ gcp_aws.PubSub("Notification Topic")
Server("Cloud Storage Bucket") ~ gcp_aws.CloudFunction("Cloud Function")
gcp_aws.CloudFunction("Cloud Function") ~ Document("Notification Payload (JSON)")
gcp_aws.CloudFunction("Cloud Function") ~ Document("Notification Payload (Text)")