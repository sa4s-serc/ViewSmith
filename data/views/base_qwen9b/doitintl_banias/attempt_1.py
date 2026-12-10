from diagrams import Diagram, Cluster
from diagrams.aws.compute import ECS, EC2
from diagrams.aws.storage import S3
from diagrams.aws.database import BigQuery
from diagrams.aws.migration import KMS
from diagrams.onprem.web import Nginx
from diagrams.onprem.database import MongoDB
from diagrams.onprem.queue import Kafka
from diagrams.programming.language import Go, Java
from diagrams.generic.network import Internet
from diagrams.programming.flowchart import StartEnd, Process, Document, Database
from diagrams.onprem.monitoring import Prometheus
from diagrams.k8s.controlplane import K8S
from diagrams.k8s.clusterconfig import HPA
from diagrams.generic.os import Linux

with Diagram("doitintl_banias: Real-Time Event Analytics Pipeline", show_owner=True):
    
    # Cloud Provider Boundary
    with Cluster("Google Cloud Platform (GCP)"):
        
        # GCP Services
        pub_sub = Kafka("Cloud Pub/Sub", _dir="N")
        gcs = S3("Cloud Storage (GCS)", _dir="B")
        bq = BigQuery("BigQuery")
        dataflow = EC2("Google Dataflow (Apache Beam)", _replicas=3)
        monitoring = Prometheus("Cloud Monitoring / Stackdriver")
        kms = KMS("Cloud KMS")
        
        # Backend Analytics Layer (Java)
        with Cluster("Analytics Layer (Java/Beam)"):
            pipeline = EC2("BaniasPipeline.java", _dir="S")
            schema_helper = Process("SchemaHelpers.java", _dir="E")
            base_map = Process("BaseMap.java", _dir="E")
            
            # Connections for Backend
            pub_sub <<-- pipeline
            pipeline <<-- schema_helper
            pipeline <<-- base_map
            pipeline >> bq
            schema_helper <<-- gcs  # Fetches schemas from GCS
            
            # Monitoring
            monitoring >> dataflow
            pipeline >> monitoring
            
    with Cluster("Ingestion Layer (Go)"):
        # Frontend Collector (Go)
        collector = Go("Collector Service (Go)", _dir="S")
        publisher = Process("Publisher Module", _dir="E")
        config = Process("Config (Viper)", _dir="E")
        
        # Connections for Frontend
        collector >> publisher
        config >> collector
        
        # Monitoring
        monitoring >> collector

    # Clients
    with Cluster("Clients"):
        web_clients = StartEnd("Web Clients", _dir="S")
        mobile_clients = StartEnd("Mobile Clients", _dir="S")
        
        web_clients >> collector
        mobile_clients >> collector

    # External/General Services
    with Cluster("Infrastructure & Networking"):
        internet = Internet("Internet")
        nginx = Nginx("Kubernetes Ingress/Nginx")
        k8s = K8S("GKE")
        hpa = HPA("Horizontal Pod Autoscaler")
        
        internet >> nginx
        nginx >> collector
        hpa >> collector
        k8s >> collector
        
        # Encryption
        kms >> collector
        kms >> dataflow
        
        # Schemas are stored in GCS
        schema_helper >> gcs

    # High-Level Flow
    with Cluster("Data Flow"):
        web_clients >> collector
        mobile_clients >> collector
        collector >> pub_sub
        pub_sub >> dataflow
        dataflow >> bq