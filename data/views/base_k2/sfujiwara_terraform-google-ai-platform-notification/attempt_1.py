from diagrams import Diagram, Edge

from diagrams.generic.blank import Blank
from diagrams.gcp.compute import ComputeEngine
from diagrams.gcp.analytics import PubSub
from diagrams.gcp.devtools import Logging
from diagrams.gcp.storage import GCS
from diagrams.onprem.ci import GithubActions
from diagrams.programming.flowchart import Action

graph_attr = {"rankdir": "LR", "splines": "true", "nodesep": 0.6, "ranksep": 0.8}
node_attr = {"fontsize": 11, "fontname": "Helvetica"}
edge_attr = {"fontsize": 9}


with Diagram(
    "AI Platform Training Job Lifecycle Notification",
    filename="architecture.png",
    outformat="png",
    direction=graph_attr["rankdir"],
    show=False,
    graph_attr=graph_attr,
    node_attr=node_attr,
    edge_attr=edge_attr,
):
    # Source components
    logging = Logging("GCP Logging")
    log_sink = Action("Log Sink", "sink")
    topic_log = PubSub("Pub/Sub\nai-platform-log")
    gcs = GCS("GCS Bucket\n(source_archive)")

    # Processing components
    cloud_function = ComputeEngine("Cloud Function\nPython 3.8")
    parse_action = Action("1. Decode & Parse", "(base64, Pydantic)")
    state_action = Action("2. Infer Job State", "(textPayload, jsonPayload)")
    publish_action = Action("3. Publish\n(notifications)")

    # Target components
    topic_notify = PubSub("Pub/Sub\nai-platform-notification")
    downstream = Blank("Downstream\nConsumers")

    # Deployment / CI relationships
    github = GithubActions("Terraform\nCI/CD")

    # Data flow edges
    logging >> log_sink
    log_sink >> topic_log
    topic_log >> cloud_function
    cloud_function >> parse_action
    parse_action >> state_action
    state_action >> publish_action
    publish_action >> topic_notify
    topic_notify >> downstream

    # Supporting relationships
    github >> cloud_function
    gcs >> cloud_function

    # Annotation for state inference
    state_action.setLabel(
        "QUEUE / SUCCEEDED / FAILED / CANCELLED\n(default: QUEUED)\n(false positive risk: substring match)"
    )