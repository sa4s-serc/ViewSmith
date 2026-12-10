import diagrams
from diagrams import Diagram, Cluster, Edge, EdgeStyle
from diagrams.generic.onprem import Server
from diagrams.gcp.analytics import PubSub, BigQuery, Dataflow
from diagrams.gcp.compute import GKE
from diagrams.gcp.storage import GCS
from diagrams.k8s.compute import Deployment, HPA
from diagrams.k8s.network import Service
from diagrams.onprem.monitoring import Prometheus


with Diagram("Banias — Event Analytics Pipeline", filename="banias_architecture", direction="TB"):
    # Frontend: Go HTTP collector
    with Cluster("Go Collector (frontend/)"):
        frontend = Server("frontend/main.go\nEntrypoint; HTTP server, OpenCensus, graceful shutdown")
        collector = Server("frontend/collector/collector.go\nHTTP handler; JSON validation via buger/jsonparser")
        publisher = Server("frontend/publisher/publisher.go\nBatches to Pub/Sub; sync.Pool recycling; retry/error accounting")
        types = Server("frontend/types/types.go\nDomain models; Error uses *uint64")

        frontend >> collector >> publisher
        types >> frontend

    # Google Cloud Pub/Sub
    pubsub = PubSub("Pub/Sub (topic/subscription)")

    # Backend: Apache Beam pipeline
    with Cluster("Apache Beam (backend/)"):
        pipeline = Dataflow("BaniasPipeline.java\nPub/Sub read → map → BigQuery write")
        base_map = Server("BaseMap.java\nDoFn: parses JSON, sets SenderID/metadata")
        pipeline << base_map

    # Kubernetes deployment on GKE
    with Cluster("Google Cloud (GKE)"):
        deployment = Deployment("Deployment (HPA 3–20 replicas)")
        hpa = HPA("Horizontal Pod Autoscaler")
        service = Service("NodePort Service")
        prometheus = Prometheus("Prometheus ServiceMonitor")

        deployment >> hpa
        deployment >> service
        service >> prometheus
        prometheus << service

    # Analytics / Storage
    with Cluster("Analytics & Storage"):
        bigquery = BigQuery("BigQuery (dynamic schema routing)")
        gcs = GCS("GCS (JSON schemas at startup)")

    # Connections
    with EdgeStyle("dashed"):
        publisher << pubsub
        frontend << pubsub

    pipeline << pubsub
    pipeline >> bigquery
    pipeline << gcs

    with EdgeStyle("dotted"):
        deployment << pubsub
        dataflow = Dataflow("Dataflow streaming runner")
        publisher << dataflow
        dataflow << bigquery
        dataflow << gcs

    # Legend note
    with Cluster("Legend"):
        note = diagrams.Generic.Blank("Config: viper + ConfigMaps; dynamic destinations; error fan-out via TupleTag")