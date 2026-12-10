from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2, Lambda, Fargate
from diagrams.aws.storage import S3, DynamoDB
from diagrams.aws.database import DynamoDB
from diagrams.aws.middleware import Kinesis, SQS
from diagrams.aws.security import IAM
from diagrams.onprem.queue import Kafka, ZooKeeper
from diagrams.k8s import K8s
from diagrams.programming.language import Python, Clojure
from diagrams.programming.language import Bash
from diagrams.onprem.iac import Terraform
from diagrams.onprem.monitoring import CloudWatch, Grafana
from diagrams.elastic import Elasticsearch
from diagrams.generic import Client
from diagrams.aws.management import CloudFormation

# Define the diagram
with Diagram("Anubis: Cloud-Native ML Benchmarking Framework", show=False, direction="TB"):
    
    # --- External Actors ---
    with Cluster("Actors"):
        user = Client("User / CI/CD Pipeline")
        cli = Client("CLI (anubis/baictl)")

    # --- Control Plane (BFF) ---
    with Cluster("Control Plane (BFF)"):
        # Core Logic
        bff = EC2("BFF (bai-bff)")
        bff << Clojure("Control Plane")
        
        # State Management
        hot_state = DynamoDB("DynamoDB")
        hot_state.label("Hot State: Job Status & Events")
        
        # Security
        iam = IAM("Kube2IAM / IAM Roles")
        iam.label("Dynamic Role Injection")

    # --- Data Plane (Execution) ---
    with Cluster("Data Plane (Execution)"):
        # Orchestrator
        executor = EC2("Executor Service")
        executor << Python("Data Plane")
        executor.label("Transpiler & Job Launcher")
        
        # Fetcher
        fetcher = EC2("Fetcher Service")
        fetcher << Python("Data Plane")
        fetcher.label("Resource Ingestion")
        
        # Watcher
        watcher = EC2("Watcher Service")
        watcher << Python("Data Plane")
        watcher.label("Status Aggregator")
        
        # Kubernetes Cluster (Native & SageMaker)
        k8s_cluster = K8s("Kubernetes Cluster (EKS)")
        with Cluster("Workload Pods"):
            main_job = K8s("Benchmark Job")
            data_puller = K8s("Data Puller Sidecar")
            metrics_pusher = K8s("Metrics Pusher Sidecar")
            metrics_extractor = K8s("Metrics Extractor Sidecar")

        # SageMaker (Alternative)
        sagemaker = Lambda("SageMaker Training Job")
        sagemaker.label("Managed Training")

    # --- Infrastructure & Data Stores ---
    with Cluster("Infrastructure & Data Stores"):
        storage = S3("S3 Bucket")
        storage.label("Datasets & Artifacts")
        
        logs = Elasticsearch("Elasticsearch")
        logs.label("Logs & Audit Trail")
        
        metrics_store = CloudWatch("CloudWatch")
        metrics_store.label("Metrics Backend")
        
        ci_cd = Terraform("Terraform / CI/CD")
        ci_cd.label("Pipeline as Code")

    # --- Observability Stack ---
    with Cluster("Observability Stack"):
        prometheus_exporter = EC2("Prometheus Kafka Exporter")
        prometheus_exporter.label("Metrics Bridge")
        
        grafana_dash = Grafana("Grafana Dashboards")
        
        fluentd = EC2("Fluentd")
        fluentd.label("Log Shipper")

    # --- Messaging Backbone ---
    kafka_cluster = Kafka("Apache Kafka (MSK)")
    kafka_cluster.label("Event Bus")
    zookeeper = ZooKeeper("Apache ZooKeeper")
    zookeeper.label("Coordination")

    # --- Connections & Data Flow ---

    # User to BFF
    user >> cli
    cli >> bff

    # BFF Operations
    bff >> hot_state
    bff >> iam
    bff >- kafka_cluster:Kinesis("CMD_SUBMIT")
    bff >- kafka_cluster:SQS("BAI_APP_EXECUTOR")
    bff >- kafka_cluster:Kinesis("BAI_APP_STATUS")

    # Fetcher Logic
    kafka_cluster >- fetcher:Kinesis("BAI_APP_FETCHER")
    fetcher >> storage
    fetcher >> zookeeper
    fetcher >- kafka_cluster:Kinesis("BAI_APP_FETCHER")

    # Executor Logic
    kafka_cluster >- executor:Kinesis("BAI_APP_EXECUTOR")
    executor >> k8s_cluster
    executor >> sagemaker
    
    # Sidecars inside K8s
    main_job >> data_puller
    main_job >> metrics_extractor
    metrics_extractor >> metrics_pusher
    
    # Metrics Flow (FIFO / Pipe)
    metrics_pusher >> prometheus_exporter
    prometheus_exporter >> CloudWatch
    prometheus_exporter >> Grafana_dash

    # Watcher Logic
    watcher >> k8s_cluster
    watcher >> sagemaker
    watcher >- kafka_cluster:Kinesis("BAI_APP_STATUS")
    watcher >> grafana_dash

    # Logging
    main_job >> fluentd
    watcher >> fluentd
    fluentd >> logs

    # Infrastructure Provisioning
    ci_cd >> k8s_cluster
    ci_cd >> storage
    ci_cd >> hot_state