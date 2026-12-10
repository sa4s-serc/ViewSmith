from diagrams import Diagram, Cloud, CloudInstance, Service
from diagrams.gcp.network import PubSub
from diagrams.gcp.database import BigQuery
from diagrams.gcs.gcs import GCS
from diagrams.programming.language import Go
from diagrams.programming.language import Java
from diagrams.programming.flowchart import StartEnd, Decision
from diagrams.gcp.compute import CloudDataflow
from diagrams.k8s.controlplane import K8s
from diagrams.aws.network import ELB
from diagrams.generic.network import Internet

diagram = Diagram("Banias: Event Analytics Pipeline", show=False)

# Define Clusters for logical grouping
frontend_cluster = K8s("Frontend Ingestion Service (Go)", "frontend")
backend_cluster = Cloud("Backend Data Pipeline (Java)", "backend")
gcp_cluster = Cloud("Google Cloud Platform", "GCP")
internet_cloud = Internet("Internet/Client Traffic")

# Frontend Components
http_collector = CloudInstance("HTTP Collector (/track)", "frontend/collector/collector.go", frontend_cluster)
publisher = CloudInstance("Async Publisher", "frontend/publisher/publisher.go", frontend_cluster)
k8s_scaler = CloudInstance("Kubernetes Autoscaler", "deploy/k8s-autoscaler.yaml", frontend_cluster)

# Backend Components
dataflow_cluster = Cloud("Cloud Dataflow Job", "dataflow-job")
pipeline = CloudInstance("BaniasPipeline", "BaniasPipeline.java", dataflow_cluster)
base_map = CloudInstance("BaseMap (Event Transformation)", "backend/BaseMap.java", dataflow_cluster)
schema_helpers = CloudInstance("SchemaHelpers", "backend/SchemaHelpers.java", dataflow_cluster)
event_destinations = CloudInstance("EventDestinations", "backend/EventDestinations.java", dataflow_cluster)
error_handler = CloudInstance("Error Handler", "backend/error-handler.java", dataflow_cluster)

# Cloud Resources
pubsub_topic = PubSub("banias-events", "projects/banias/topics/events")
gcs_bucket = GCS("SCHEMAS_BUCKET", "projects/banias/buckets/schemas")
bq_dataset = Cloud("analytics-dataset", "projects/banias/datasets/analytics")
errors_table = Cloud("errors_table", "projects/banias/datasets/errors")
main_table = Cloud("Dynamic BigQuery Tables", "projects/banias/datasets/dynamic-views")

# Connections
diagram + internet_cloud --> ELB("Load Balancer")
diagram + ELB --> http_collector
diagram + http_collector --> publisher
diagram + publisher --> pubsub_topic
diagram + pubsub_topic --> backend_cluster
diagram + schema_helpers --> gcs_bucket
diagram + pipeline --> schema_helpers
diagram + pipeline --> event_destinations
diagram + event_destinations --> main_table
diagram + error_handler --> errors_table
diagram + schema_helpers --> pipeline
diagram + backend_cluster --> gcp_cluster