from diagrams import Diagram, Edge

from diagrams.gcp.ml import AIPlatform
from diagrams.gcp.analytics import PubSub
from diagrams.gcp.storage import GCS
from diagrams.gcp.compute import ComputeEngine
from diagrams.onprem.vcs import Github
from diagrams.programming.language import Python
from diagrams.generic.blank import Blank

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
    gcp = AIPlatform("Google Cloud AI Platform")
    logging = PubSub("Logging\nProject")
    log_topic = PubSub("Pub/Sub\nai-platform-log")
    cloud_function = ComputeEngine("Cloud Function\nPython 3.8")
    notify_topic = PubSub("Pub/Sub\nai-platform-notification")
    gcs = GCS("GCS Bucket\n(source_archive)")
    github = Github("Terraform\nCI/CD")
    downstream = Blank("Downstream\nConsumers")

    gcp >> logging
    logging >> log_topic
    log_topic >> cloud_function
    cloud_function >> notify_topic
    notify_topic >> downstream
    github >> cloud_function
    gcs >> cloud_function
    state_action = Edge(
        cloud_function,
        notify_topic,
        label="Infers state:\nQUEUED / SUCCEEDED /\nFAILED / CANCELLED\n(default: QUEUED)",
        style="dashed",
    )