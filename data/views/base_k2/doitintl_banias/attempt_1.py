import diagrams

with diagrams.Layout/GraphLayout() as diagram:
    frontend = diagrams.Go.Go(
        "frontend/main.go\n\nEntrypoint; wires HTTP server, OpenCensus metrics, graceful shutdown via oklog/group"
    )
    collector = diagrams.Go.Go(
        "frontend/collector/collector.go\n\nHTTP handler; parses and validates events via buger/jsonparser"
    )
    publisher = diagrams.Go.Go(
        "frontend/publisher/publisher.go\n\nBatches and publishes to Pub/Sub with retry/error accounting; partial-success tolerant"
    )
    types = diagrams.Go.Go(
        "frontend/types/types.go\n\nDomain models; Error type uses *uint64 pointer for index omission"
    )
    backend_pipeline = diagrams.Programming.Flowchart(
        "backend/BaniasPipeline.java\n\nCore Beam orchestration (Pub/Sub read → map → BigQuery write)"
    )
    base_map = diagrams.Programming.Flowchart(
        "backend/BaseMap.java\n\nDoFn base parsing JSON, setting SenderID/metadata"
    )
    gcp_gcs = diagrams.GCP.Storage.GCS
    gcp_pubsub = diagrams.GCP.Analytics.PubSub
    gcp_bigquery = diagrams.GCP.Analytics.BigQuery
    gcp_dataflow = diagrams.GCP.Analytics.Dataflow
    k8s_deployment = diagrams.Kubernetes.Compute.Deployment
    k8s_hpa = diagrams.Kubernetes.ClusterConfig.HPA
    k8s_service = diagrams.Kubernetes.Network.Service
    k8s_prometheus = diagrams.OnPrem.Monitoring.Prometheus

    frontend >> collector
    collector >> publisher
    publisher >> gcp_pubsub
    gcp_pubsub >> gcp_dataflow
    gcp_dataflow >> backend_pipeline
    gcp_gcs >> backend_pipeline
    backend_pipeline >> gcp_bigquery
    backend_pipeline << base_map
    types >> frontend
    k8s_deployment >> k8s_hpa
    k8s_deployment >> k8s_service
    k8s_service >> k8s_prometheus
    k8s_prometheus >> k8s_service

    diagram.render("banias_architecture", out="png")