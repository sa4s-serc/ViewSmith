from diagrams import Cloud, Node, Graph, Edge, Comment
from diagrams.aws.general import Client, Server
from diagrams.k8s.controlplane import K8S
from diagrams.aws.compute import EKS
from diagrams.k8s.compute import Pod, CronJob, Job, DaemonSet
from diagrams.onprem.queue import Kafka
from diagrams.aws.database import DynamoDB, Elasticsearch
from diagrams.aws.analytics import CloudWatch
from diagrams.onprem.monitoring import Prometheus
from diagrams.aws.network import ApplicationLoadBalancer, Route53
from diagrams.onprem.gitops import ArgoCD
from diagrams.aws.management import CodePipeline, CodeBuild
from diagrams.alibabacloud.network import VPC
from diagrams.onprem.network import Consul
from diagrams.onprem.monitoring import Fluentd
from diagrams.elastic.elasticsearch import Elasticsearch as ES
from diagrams.elastic.agent import Agent
from diagrams.onprem.iac import Terraform
from diagrams.programming.language import Python, Bash, Clojure, Go, Terraform as TF
from diagrams.programming.framework import Helm, Kustomize
from diagrams.awesome.monitoring import Grafana
from diagrams.onprem.logging import Loki
from diagrams.aws.ml import SageMaker

# Define nodes for components
anubis_cli = Node("anubis (CLI Client)", style="black", shape="box", color="#444444")
client_lib = Node("client-lib (Python Lib)", style="black", shape="box", color="#444444")
baictl = Node("baictl (Admin CLI)", style="black", shape="box", color="#444444")
bai_bff = Node("bai-bff (Backend Gateway)", style="black", shape="box", color="#882222") # Clojure color
executor = Node("Executor Service", style="black", shape="box", color="#226622") # Python color
fetcher = Node("Fetcher Service", style="black", shape="box", color="#226622") # Python color
metrics_pusher = Node("Metrics Pusher", style="black", shape="box", color="#226622")
watcher = Node("Watcher Service", style="black", shape="box", color="#226622")
report_gen = Node("Reporting Engine", style="black", shape="box", color="#226622")

# Infrastructure Nodes
ek_cluster = Node("EKS Cluster", shape="box", color="#226622")
msk_kafka = Node("Apache Kafka (MSK)", shape="box", color="#226622")
elasticsearch_cluster = Node("Elasticsearch Cluster", shape="box", color="#226622")
zookeeper = Node("Apache ZooKeeper", shape="box", color="#226622")
dynamodb = Node("DynamoDB", shape="box", color="#226622")
s3_bucket = Node("S3 Bucket", shape="box", color="#226622")
bastion = Node("Bastion Host", shape="box", color="#226622")
vpc = Node("VPC", shape="box", color="#226622")

# Orchestrators
argo_cd = Node("ArgoCD", shape="box", color="#226622")
code_pipeline = Node("AWS CodePipeline", shape="box", color="#226622")
code_build = Node("AWS CodeBuild", shape="box", color="#226622")
terraform = Node("Terraform", shape="box", color="#226622")

# Sidecar Components (representing the pattern)
metrics_extractor_sidecar = Node("Metrics Extractor Sidecar", shape="box", color="#444444")
metrics_pusher_sidecar = Node("Metrics Pusher Sidecar", shape="box", color="#444444")
data_puller_sidecar = Node("Data Puller Init Container", shape="box", color="#444444")
metrics_pusher_pod = Node("Metrics Pusher Pod", shape="box", color="#444444")

# Create Graph
g = Graph("AWS Benchmark AI (Anubis) Architecture", dir="bottom")

# Define Clients
g.add(anubis_cli)
g.add(client_lib)
g.add(baictl)

# Define Core Services
g.add(bai_bff)
g.add(fetcher)
g.add(executor)
g.add(metrics_pusher)
g.add(watcher)
g.add(report_gen)

# Define Infrastructure
g.add(ek_cluster)
g.add(msk_kafka)
g.add(elasticsearch_cluster)
g.add(dynamodb)
g.add(s3_bucket)
g.add(bastion)
g.add(vpc)
g.add(zookeeper)

# Add Orchestrators
g.add(argo_cd)
g.add(code_pipeline)
g.add(code_build)
g.add(terraform)

# Add Sidecar/Worker Pods
g.add(metrics_extractor_sidecar)
g.add(metrics_pusher_sidecar)
g.add(data_puller_sidecar)
g.add(metrics_pusher_pod)

# Define Relationships (Edges)
# Client Layer to BFF
g.add(Edge(anubis_cli, bai_bff, style="dashed", label="HTTPS/JSON"))
g.add(Edge(client_lib, bai_bff, style="dashed", label="HTTPS/JSON"))
g.add(Edge(baictl, terraform, style="dashed", label="CLI Commands"))

# BFF to Kafka (Event Driven)
g.add(Edge(bai_bff, msk_kafka, style="dashed", label="Kafka Source/Sink", direction="both"))

# Kafka to Services
g.add(Edge(msk_kafka, executor, style="dashed", label="Kafka Message"))
g.add(Edge(msk_kafka, fetcher, style="dashed", label="Kafka Message"))
g.add(Edge(msk_kafka, watcher, style="dashed", label="Kafka Message"))

# Service to Infrastructure
g.add(Edge(executor, ek_cluster, style="dashed", label="Kubernetes Jobs/Pods"))
g.add(Edge(fetcher, s3_bucket, style="dashed", label="S3 Write/Read"))
g.add(Edge(fetcher, dynamodb, style="dashed", label="DynamoDB Write"))
g.add(Edge(watcher, ek_cluster, style="dashed", label="Pod Status Polling"))

# Sidecar Pattern Details
g.add(Edge(executor, metrics_extractor_sidecar, style="dashed", label="Container IPC"))
g.add(Edge(metrics_extractor_sidecar, metrics_pusher_sidecar, style="dashed", label="Metrics Aggregation"))
g.add(Edge(metrics_pusher_sidecar, CloudWatch, style="dashed", label="Prometheus/CloudWatch"))
g.add(Edge(metrics_pusher_sidecar, ES, style="dashed", label="Elasticsearch"))
g.add(Edge(metrics_pusher_sidecar, Loki, style="dashed", label="Loki Logs"))

# Infrastructure Management
g.add(Edge(bastion, vpc, style="dashed", label="SSH Access"))
g.add(Edge(terraform, vpc, style="dashed", label="Provision VPC/Networks"))
g.add(Edge(terraform, ek_cluster, style="dashed", label="Provision Cluster"))
g.add(Edge(code_pipeline, code_build, style="dashed", label="Trigger Build"))
g.add(Edge(code_build, s3_bucket, style="dashed", label="Push Docker Images"))
g.add(Edge(argo_cd, ek_cluster, style="dashed", label="Sync Configs"))

# Data Flow (Static)
g.add(Edge(bai_bff, dynamodb, style="dashed", label="Job Status"))
g.add(Edge(bai_bff, s3_bucket, style="dashed", label="Script Upload"))
g.add(Edge(fetcher, zookeeper, style="dashed", label="Distributed Lock"))

# Add Comments for Architecture Principles
g.add(Comment("Event-Driven Microservices", pos=(0, -30), color="black", bbox="2,2,10,10"))
g.add(Comment("Sidecar & Init Container Pattern", pos=(0, 30), color="black", bbox="2,2,10,10"))
g.add(Comment("Stateless & Ephemeral Design", pos=(-30, 30), color="black", bbox="2,2,10,10"))
g.add(Comment("Infrastructure as Code (Terraform/Helm)", pos=(30, 30), color="black", bbox="2,2,10,10"))

# Render
g.render()