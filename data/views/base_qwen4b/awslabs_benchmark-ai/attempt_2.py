from diagrams import Cloud, Node, Graph, Edge, Comment
from diagrams.aws.general import Client
from diagrams.aws.network import Network
from diagrams.onprem.queue import Kafka
from diagrams.onprem.network import VPC
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.aws.database import DynamoDB
from diagrams.k8s.controlplane import K8S
from diagrams.k8s.compute import Pod
from diagrams.k8s.compute import Job
from diagrams.k8s.rbac import RB
from diagrams.onprem.iac import Terraform
from diagrams.programming.language import Python, Bash, Clojure, Go
from diagrams.programming.framework import Helm, Kustomize
from diagrams.programming.flowchart import StartEnd, Process, Decision, Loop
from diagrams.onprem.gitops import ArgoCD
from diagrams.aws.migration import CloudFormation
from diagrams.k8s.others import CronJob
from diagrams.k8s.clusterconfig import HPA
from diagrams.elastic.logging import Fluentd
from diagrams.onprem.logging import Loki
from diagrams.gcp.network import PubSub
from diagrams.onprem.network import Consul
from diagrams.onprem.iac import Ansible
from diagrams.programming.framework import Django
from diagrams.programming.language import Scala

# Define Graph
g = Graph("AWS Benchmark AI (Anubis) Architecture", dir="bottom", bgcolor="#f0f0f0")

# Define Client Layer
anubis = Node("anubis (CLI Client)", shape="box", color="#0055aa", fontColor="white")
client_lib = Node("client-lib (Python Lib)", shape="box", color="#0055aa", fontColor="white")
baictl = Node("baictl (Admin CLI)", shape="box", color="#0055aa", fontColor="white")

# Define Core Gateway
bai_bff = Node("bai-bff (Backend Gateway)", shape="box", color="#882222", fontColor="white") # Clojure

# Define Event Bus
msk_kafka = Node("Apache Kafka (MSK)", shape="box", color="#0079bf", fontColor="white")

# Define Infrastructure
eks_cluster = Node("EKS Cluster", shape="box", color="#0079bf", fontColor="white")
vpc = Node("VPC", shape="box", color="#0079bf", fontColor="white")
s3_bucket = Node("S3 Bucket", shape="box", color="#0079bf", fontColor="white")
elasticsearch = Node("Elasticsearch Cluster", shape="box", color="#0079bf", fontColor="white")
dynamodb = Node("DynamoDB", shape="box", color="#0079bf", fontColor="white")
zookeeper = Node("Apache ZooKeeper", shape="box", color="#0079bf", fontColor="white")
bastion = Node("Bastion Host", shape="box", color="#0079bf", fontColor="white")
consul = Node("Consul (Service Discovery)", shape="box", color="#0079bf", fontColor="white")

# Define Execution Engine
executor = Node("Executor Service", shape="box", color="#226622", fontColor="white") # Python
fetcher = Node("Fetcher Service", shape="box", color="#226622", fontColor="white") # Python

# Define Observability
metrics_pusher = Node("Metrics Pusher", shape="box", color="#226622", fontColor="white")
watcher = Node("Watcher Service", shape="box", color="#226622", fontColor="white")
report_gen = Node("Reporting Engine", shape="box", color="#226622", fontColor="white")

# Define Sidecars (Represented as part of Pod)
metrics_extractor = Node("Metrics Extractor", shape="box", color="#444444", fontColor="white")
metrics_pusher_sidecar = Node("Metrics Pusher Sidecar", shape="box", color="#444444", fontColor="white")
data_puller = Node("Data Puller Init Container", shape="box", color="#444444", fontColor="white")

# Define CI/CD
code_pipeline = Node("AWS CodePipeline", shape="box", color="#0079bf", fontColor="white")
code_build = Node("AWS CodeBuild", shape="box", color="#0079bf", fontColor="white")
argo_cd = Node("ArgoCD", shape="box", color="#0079bf", fontColor="white")
terraform = Node("Terraform", shape="box", color="#0079bf", fontColor="white")
kustomize = Node("Kustomize", shape="box", color="#555", fontColor="white")
helm = Node("Helm", shape="box", color="#555", fontColor="white")
ansible = Node("Ansible", shape="box", color="#555", fontColor="white")

# Add Nodes
g.add(anubis)
g.add(client_lib)
g.add(baictl)
g.add(bai_bff)
g.add(msk_kafka)
g.add(eks_cluster)
g.add(vpc)
g.add(s3_bucket)
g.add(elasticsearch)
g.add(dynamodb)
g.add(zookeeper)
g.add(bastion)
g.add(consul)
g.add(executor)
g.add(fetcher)
g.add(metrics_pusher)
g.add(watcher)
g.add(report_gen)
g.add(metrics_extractor)
g.add(metrics_pusher_sidecar)
g.add(data_puller)
g.add(code_pipeline)
g.add(code_build)
g.add(argo_cd)
g.add(terraform)
g.add(kustomize)
g.add(helm)
g.add(ansible)

# Define Edges - Client to Gateway
g.add(Edge(anubis, bai_bff, label="TOML Descriptor", style="dashed"))
g.add(Edge(client_lib, bai_bff, label="JSON Stream", style="dashed"))
g.add(Edge(baictl, terraform, label="Infrastructure Cmd", style="dashed"))

# Define Gateway to Kafka
g.add(Edge(bai_bff, msk_kafka, label="Event Router", style="dashed"))

# Define Kafka to Services
g.add(Edge(msk_kafka, executor, label="Job Trigger", style="dashed"))
g.add(Edge(msk_kafka, fetcher, label="Data Request", style="dashed"))
g.add(Edge(msk_kafka, watcher, label="Status Update", style="dashed"))
g.add(Edge(msk_kafka, metrics_pusher, label="Metrics Data", style="dashed"))

# Define Infrastructure Management
g.add(Edge(terraform, vpc, label="Provision VPC", style="dashed"))
g.add(Edge(terraform, eks_cluster, label="Provision EKS", style="dashed"))
g.add(Edge(terraform, bastion, label="Bastion Host", style="dashed"))
g.add(Edge(bastion, vpc, label="SSH Access", style="dashed"))

# Define CI/CD Flow
g.add(Edge(code_pipeline, code_build, label="Trigger Build", style="dashed"))
g.add(Edge(code_build, s3_bucket, label="Push Image", style="dashed"))
g.add(Edge(code_pipeline, eks_cluster, label="Deploy Config", style="dashed"))
g.add(Edge(argo_cd, eks_cluster, label="Sync State", style="dashed"))
g.add(Edge(terraform, code_pipeline, label="Repo Source", style="dashed"))

# Define Execution Logic
# Executor generates resources
g.add(Edge(executor, Job, label="Generate Job", style="dotted", shape="cylinder"))
g.add(Edge(executor, CronJob, label="Generate CronJob", style="dotted", shape="cylinder"))
g.add(Edge(executor, Pod, label="Generate Pod", style="dotted", shape="cylinder"))

# Fetcher Logic
g.add(Edge(fetcher, s3_bucket, label="Download Data", style="dashed"))
g.add(Edge(fetcher, dynamodb, label="Status Update", style="dashed"))
g.add(Edge(fetcher, zookeeper, label="Distributed Lock", style="dashed"))

# Sidecar Pattern
g.add(Edge(executor, metrics_extractor, label="Log Stream", style="dashed"))
g.add(Edge(metrics_extractor, metrics_pusher_sidecar, label="Metrics Aggregation", style="dashed"))
g.add(Edge(metrics_pusher_sidecar, Prometheus, label="Push Metrics", style="dashed"))
g.add(Edge(metrics_pusher_sidecar, Elasticsearch, label="Log to ES", style="dashed"))
g.add(Edge(metrics_pusher_sidecar, Loki, label="Log to Loki", style="dashed"))

# Data Store Connections
g.add(Edge(bai_bff, dynamodb, label="Job Status", style="dashed"))
g.add(Edge(bai_bff, s3_bucket, label="Script Upload", style="dashed"))
g.add(Edge(executor, eks_cluster, label="K8s Resources", style="dashed"))
g.add(Edge(watcher, eks_cluster, label="Status Poll", style="dashed"))

# CI/CD Tools
g.add(Edge(kustomize, eks_cluster, label="K8s Patch", style="dashed"))
g.add(Edge(helm, eks_cluster, label="RBAC Config", style="dashed"))
g.add(Edge(ansible, eks_cluster, label="Config Mgmt", style="dashed"))

# Comments for Architecture Principles
g.add(Comment("Event-Driven Microservices", pos=(0, -30), color="black", bbox="2,2,10,10"))
g.add(Comment("Sidecar & Init Container Pattern", pos=(0, 30), color="black", bbox="2,2,10,10"))
g.add(Comment("Stateless & Ephemeral Design", pos=(-30, 30), color="black", bbox="2,2,10,10"))
g.add(Comment("Infrastructure as Code", pos=(30, 30), color="black", bbox="2,2,10,10"))
g.add(Comment("Polyglot Architecture", pos=(-50, -50), color="black", bbox="2,2,10,10"))

# Render
g.render("arch_view.png")