from diagrams import Cluster, Cloud, Diagram
from diagrams.aws.general import Client
from diagrams.aws.compute import EC2
from diagrams.aws.network import ALB, ELB, Route53
from diagrams.k8s.controlplane import K8S
from diagrams.k8s.compute import Pod
from diagrams.alibabacloud.storage import OSS
from diagrams.alibabacloud.database import ApsaradbMongodb
from diagrams.alibabacloud.compute import ElasticContainerService
from diagrams.aws.migration import Snowball
from diagrams.programming.framework import FastAPI
from diagrams.programming.language import Python
from diagrams.programming.flowchart import Loop
from diagrams.aws.storage import S3
from diagrams.programming.language import Bash

diagram = Diagram("Policy Guru Chatbot Architecture", show=False)

# Infrastructure Layer
diagram << Cluster("AWS Infrastructure & Data Sources") >>
diagram += Cloud("AWS Cloud")
diagram += OSS("Policy Documents (S3/OSS)")
diagram += Cloud("Qdrant Vector DB")
diagram += Bash("Snowball Edge Device")

# Data Plane Service
diagram += Cluster("Data Plane (data_preloader)")
diagram += EC2("data_preloader")
diagram += Cloud("Batches (S3 -> DB)")

# Application Plane Service
diagram += Cluster("Application Plane (app)")
diagram += EC2("app")
diagram += Pod("Chainlit Frontend")
diagram += EC2("agent_utils")
diagram += Cloud("OpenAI API (gpt-3.5-turbo-16k)")

# User Interface
diagram += Client("User")

# Connections
diagram += Route53("route53")
diagram += ALB("Load Balancer")
diagram += Loop("S3 Download")
diagram += Loop("PDF Parsing")
diagram += Loop("Embedding")
diagram += Loop("Vector Ingestion")
diagram += Loop("Query")
diagram += Loop("ReAct Reasoning")
diagram += Loop("Tool Execution")
diagram += Loop("Inline PDF Attachment")