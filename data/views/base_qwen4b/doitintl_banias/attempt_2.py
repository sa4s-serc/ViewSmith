from diagrams import Diagram, Cloud, CloudInstance
from diagrams.aws.general import Client
from diagrams.gcp.network import PubSub
from diagrams.gcp.database import BigQuery
from diagrams.gcs.gcs import GCS
from diagrams.programming.language import Go
from diagrams.onprem.database import Cassandra
from diagrams.programming.flowchart import StartEnd, Decision
from diagrams.gcp.compute import CloudDataflow

diagram = Diagram("Banias: Event Analytics Pipeline", show=False)

# Define Clusters for logical grouping
frontend_cluster = Cloud("Frontend Ingestion Service", "frontend/")
backend_cluster = Cloud("Backend Data Pipeline", "backend/")
gcp_cluster = Cloud("Google Cloud Platform", "GCP")

# Frontend Components
client = Client("Client App")
ingestion_svc = Go("Ingestion Service", "frontend/main.go")
http_collector = CloudInstance("HTTP Collector ( /track )", "collector/collector.go", ingestion_svc)
publisher = CloudInstance("Async Publisher", "publisher/publisher.go", ingestion_svc)

# Backend Components
dataflow_cluster = Cloud("Cloud Dataflow Cluster", "dataflow-job")
pipeline = CloudInstance("BaniasPipeline", "BaniasPipeline.java", dataflow_cluster)
base_map = CloudInstance("BaseMap (Event Transformation)", "BaseMap.java", dataflow_cluster)
schema_helpers = CloudInstance("SchemaHelpers", "SchemaHelpers.java", dataflow_cluster)
event_destinations = CloudInstance("EventDestinations", "EventDestinations.java", dataflow_cluster)

# Cloud Resources
pubsub_topic = PubSub("event-data", "events-topic")
gcs_bucket = CloudInstance("SCHEMAS_BUCKET", "schemas-pool", GCS)
bq_dataset = CloudInstance("analytics-dataset", "bigquery-dataset", BigQuery)
errors_table = CloudInstance("errors_table", "errors-pool", BigQuery)

# Connections
diagram + Client("Client App") --> http_collector
diagram + http_collector --> publisher
diagram + publisher --> pubsub_topic
diagram + pubsub_topic --> pipeline
diagram + pipeline --> base_map
diagram + base_map --> schema_helpers
diagram + schema_helpers --> gcs_bucket
diagram + schema_helpers --> pipeline
diagram + pipeline --> event_destinations
diagram + event_destinations --> bq_dataset
diagram + event_destinations --> errors_table
diagram + gcs_bucket --> bq_dataset