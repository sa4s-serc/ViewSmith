import diagrams
from diagrams import Diagram, Edge, Cluster

with Diagram("Banias — Event Analytics Pipeline", filename="banias_architecture", out="png", direction="TB"):
    with Cluster("Go Collector (frontend/)"):
        frontend = diagrams.GCP.General.Generic("frontend/main.go\nEntrypoint; HTTP server, OpenCensus metrics, graceful shutdown")
        collector = diagrams.GCP.General.Generic("frontend/collector/collector.go\nHTTP handler; JSON validation via buger/jsonparser")
        publisher = diagrams.GCP.General.Generic("frontend/publisher/publisher.go\nBatches events to Pub/Sub; retry/error accounting; sync.Pool recycling")
        types = diagrams.GCP.General.Generic("frontend/types/types.go\nDomain models; Error uses *uint64 for index omission")
        frontend >> collector >> publisher
        types >> frontend

    with Cluster("Apache Beam (backend/)"):
        pipeline = diagrams.GCP.Analytics.Dataflow(
            "BaniasPipeline.java\nCore Beam orchestration: Pub/Sub read → map → BigQuery write"
        )
        base_map = diagrams.GCP.Analytics.Dataflow(
            "BaseMap.java\nDoFn base: parses JSON, sets SenderID/metadata"
        )
        pipeline << base_map

    gcp_pubsub = diagrams.GCP.Analytics.PubSub("Pub/Sub (topic/subscription)")

    with Cluster("Google Cloud"):
        pubsub = gcp_pubsub
        dataflow = diagrams.GCP.Analytics.Dataflow("Dataflow (streaming runner)")

        with Cluster("Kubernetes (GKE)"):
            k8s_deployment = diagrams.Kubernetes.Compute.Deployment("Deployment (HPA 3–20 replicas)")
            k8s_hpa = diagrams.Kubernetes.ClusterConfig.HPA("Horizontal Pod Autoscaler")
            k8s_service = diagrams.Kubernetes.Network.Service("NodePort Service")
            k8s_prometheus = diagrams.OnPrem.Monitoring.Prometheus("Prometheus ServiceMonitor")

            k8s_deployment >> k8s_hpa
            k8s_deployment >> k8s_service
            k8s_service >> k8s_prometheus
            k8s_prometheus << k8s_service

        with Cluster("Analytics / Storage"):
            bigquery = diagrams.GCP.Analytics.BigQuery("BigQuery (dynamic schema routing)")
            gcs = diagrams.GCP.Storage.GCS("GCS (JSON schemas at startup)")

            publisher >> dataflow
            dataflow << bigquery
            dataflow << gcs

    with EdgeStyle("dashed"):
        gcp_pubsub << publisher

with EdgeStyle("hidden"):
    pass