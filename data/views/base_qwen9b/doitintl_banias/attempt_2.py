from diagrams import Diagram, Cluster
from diagrams.gcp.compute import GKE, ComputeEngine
from diagrams.gcp.compute import DataflowApache
from diagrams.gcp.storage import CloudStorage
from diagrams.gcp.ml import BigQuery
from diagrams.gcp.network import CloudPubSub
from diagrams.k8s.controlplane import K8S
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.queue import Kafka
from diagrams.onprem.web import Nginx
from diagrams.generic.network import Internet
from diagrams.generic.os import Android, Windows
from diagrams.generic.compute import Server
from diagrams.programming.language import Go, Java
from diagrams.programming.flowchart import Process, Data, Database

with Diagram("doitintl_banias: Real-Time Event Analytics Pipeline", show_owner=True):

    # Clients
    with Cluster("Clients"):
        web_clients = Server("Web Clients")
        mobile_clients = Server("Mobile Clients")
        internet = Internet("Internet")

    # Ingestion Layer (Speed Layer)
    with Cluster("Ingestion Layer (Go)"):
        collector = Go("Collector Service (Go)")
        collector_logic = Process("Collector Logic", _dir="N")
        publisher = Process("Publisher (Batching)")
        config = Process("Config (Viper)")
        metrics = Prometheus("Prometheus Metrics")
        
        # Internal Ingestion Flow
        web_clients >> collector
        mobile_clients >> collector
        collector >> collector_logic
        collector_logic >> publisher
        config >> collector
        collector >> metrics

    # Messaging Layer
    with Cluster("Messaging Layer"):
        pub_sub = CloudPubSub("Cloud Pub/Sub")
        
        # Flow from Ingestion to Pub/Sub
        publisher >> pub_sub

    # Analytics Layer (Batch/Processing Layer)
    with Cluster("Analytics Layer (Java/Beam)"):
        dataflow_job = DataflowApache("Dataflow Job (Java)")
        pipeline_logic = Process("BaniasPipeline.java")
        schema_helper = Process("Schema Helpers")
        base_map = Process("BaseMap.java")
        
        # Internal Analytics Flow
        dataflow_job >> pipeline_logic
        pipeline_logic >> base_map
        schema_helper >> pipeline_logic
        
        # Schema fetching from GCS
        cloud_storage = CloudStorage("Cloud Storage (GCS)")
        schema_helper <<-- cloud_storage

    # Storage Layer
    with Cluster("Storage Layer"):
        big_query = BigQuery("BigQuery")
        # BigQuery accepts data from Dataflow
        dataflow_job >> big_query

    # Infrastructure & Orchestration
    with Cluster("Infrastructure (GCP/K8s)"):
        gke = GKE("GKE Cluster")
        ingress = Nginx("Ingress/Nginx")
        autoscaler = K8S("HPA")

    with Diagram("doitintl_banias: Real-Time Event Analytics Pipeline", show_owner=True):

        # Clients
        with Cluster("Clients"):
            web_clients = Server("Web Clients")
            mobile_clients = Server("Mobile Clients")
            internet = Internet("Internet")

        # Ingestion Layer (Speed Layer)
        with Cluster("Ingestion Layer (Go)"):
            collector = Go("Collector Service (Go)")
            collector_logic = Process("Collector Logic", _dir="N")
            publisher = Process("Publisher (Batching)")
            config = Process("Config (Viper)")
            metrics = Prometheus("Prometheus Metrics")
            
            # Internal Ingestion Flow
            web_clients >> collector
            mobile_clients >> collector
            collector >> collector_logic
            collector_logic >> publisher
            config >> collector
            collector >> metrics

        # Messaging Layer
        with Cluster("Messaging Layer"):
            pub_sub = CloudPubSub("Cloud Pub/Sub")
            
            # Flow from Ingestion to Pub/Sub
            publisher >> pub_sub

        # Analytics Layer (Batch/Processing Layer)
        with Cluster("Analytics Layer (Java/Beam)"):
            dataflow_job = DataflowApache("Dataflow Job (Java)")
            pipeline_logic = Process("BaniasPipeline.java")
            schema_helper = Process("Schema Helpers")
            base_map = Process("BaseMap.java")
            
            # Internal Analytics Flow
            dataflow_job >> pipeline_logic
            pipeline_logic >> base_map
            schema_helper >> pipeline_logic
            
            # Schema fetching from GCS
            cloud_storage = CloudStorage("Cloud Storage (GCS)")
            schema_helper <<-- cloud_storage

        # Storage Layer
        with Cluster("Storage Layer"):
            big_query = BigQuery("BigQuery")
            # BigQuery accepts data from Dataflow
            dataflow_job >> big_query

        # Infrastructure & Orchestration
        with Cluster("Infrastructure (GCP/K8s)"):
            gke = GKE("GKE Cluster")
            ingress = Nginx("Ingress/Nginx")
            autoscaler = K8S("HPA")

        # Connections
        internet >> web_clients
        internet >> mobile_clients
        collector >> pub_sub
        pub_sub >> dataflow_job
        dataflow_job >> big_query
        schema_helper <<-- cloud_storage
        metrics <<-- collector
        autoscaler >> collector
        ingress >> collector