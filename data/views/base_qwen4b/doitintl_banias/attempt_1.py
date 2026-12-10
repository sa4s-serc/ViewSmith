from diagrams import Cluster, Cloud, Diagram, CloudInstance
from diagrams.aws.general import Client
from diagrams.gcp.network import PubSub
from diagrams.gcp.database import BigQuery
from diagrams.alibabacloud.application import ApiGateway
from diagrams.aws.security import IAM
from diagrams.programming.language import Go, Java
from diagrams.k8s.controlplane import K8S
from diagrams.aws.storage import S3
from diagrams.gcp.compute import CloudDataflow
from diagrams.onprem.database import Cassandra
from diagrams.programming.flowchart import StartEnd, Diamond
from diagrams.gcp.storage import GCS
from diagrams.onprem.queue import Kafka

diagram = Diagram("Banias: Event Analytics Pipeline", show=False)

# Define Components
frontend_cluster = Cluster("Frontend Ingestion Service", "frontend/")
backend_cluster = Cluster("Backend Data Pipeline", "backend/")
cloud_cluster = Cluster("Google Cloud Platform", "GCP")

# Components
client = Client("Client App")
ingestion_service = Go("Ingestion Service", "frontend/main.go")
http_collector = Diamond("HTTP Collector", "/track")
async_publisher = Diamond("Async Publisher", "publisher/publisher.go")
dataflow_cluster = Cloud("Cloud Dataflow Cluster", "backend/dataflow-job")
dataflow_pipeline = CloudInstance("BaniasPipeline", "BaniasPipeline.java", dataflow_cluster)
base_map = CloudInstance("BaseMap", "BaseMap.java", dataflow_cluster)
schema_helpers = CloudInstance("SchemaHelpers", "SchemaHelpers.java", dataflow_cluster)
event_destinations = CloudInstance("EventDestinations", "EventDestinations.java", dataflow_cluster)

# Cloud Resources
pubsub_topic = PubSub("event-data", "events-topic")
gcs_bucket = CloudInstance("SCHEMAS_BUCKET", "schemas-pool", GCS)
bq_dataset = CloudInstance("analytics-dataset", "bigquery-dataset", BigQuery)
errors_table = CloudInstance("errors_table", "errors-pool", BigQuery)

# Connections
diagram + Client("Client App") --> http_collector
diagram + http_collector --> async_publisher
diagram + async_publisher --> pubsub_topic
diagram + pubsub_topic --> dataflow_pipeline
diagram + dataflow_pipeline --> base_map
diagram + base_map --> schema_helpers
diagram + schema_helpers --> gcs_bucket
diagram + schema_helpers --> dataflow_pipeline
diagram + dataflow_pipeline --> event_destinations
diagram + event_destinations --> bq_dataset
diagram + dataflow_pipeline --> errors_table
diagram + event_destinations --> errors_table
diagram + dataflow_pipeline --> bq_dataset
diagram + bq_dataset --> K8S("Kubernetes Cluster", "production-cluster")
diagram + bq_dataset --> IAM("IAM Service", "iam-service")
diagram + errors_table --> BigQuery("BigQuery", "bigquery-dataset")
diagram + gcs_bucket --> BigQuery("BigQuery", "bigquery-dataset")