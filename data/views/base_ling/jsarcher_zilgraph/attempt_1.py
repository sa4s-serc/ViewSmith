from diagrams import Diagram, Component, Node, Edge
from diagrams.aws.blockchain import Blockchain
from diagrams.aws.compute import EC2, ELB, EKS
from diagrams.aws.database import MongoDB, Elasticsearch
from diagrams.aws.ml import PyTorchOnAWS
from diagrams.aws.network import VPC, NLB, VPCPeering
from diagrams.aws.security import IAM, KMS, WAF
from diagrams.k8s.controlplane import K8S, K8SKubernetes
from diagrams.azure.compute import AzureCompute
from diagrams.azure.database import AzureSQL
from diagrams.azure.identity import AzureIdentity
from diagrams.programming.framework import Flask
from diagrams.saas.cdn import Cloudflare
from diagrams.saas.crm import Zendesk
from diagrams.saas.logging import Datadog
from diagrams.saas.chat import Slack
from diagrams.generic.os import Ubuntu
from diagrams.ibm.blockchain import HyperledgerFabric
from diagrams.ibm.data import MongoDB
from diagrams.azure.database import CosmosDB
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import PyTorchOnAWS
from diagrams.aws.ml import SageMaker
from diagrams.azure.compute import AKS
from diagrams.aws.network import VPC
from diagrams.aws.security import IAM, KMS, WAF
from diagrams.aws.storage import S3
from diagrams.aws.integration import SQS
from diagrams.aws.integration import SNS
from diagrams.aws.integration import MQ
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import EC2
from diagrams.aws.database import Elasticsearch
from diagrams.aws.blockchain import Blockchain
from diagrams.azure.compute import AzureCompute
from diagrams.azure.identity import AzureIdentity
from diagrams.k8s.controlplane import K8S
from diagrams.aws.network import VPC
from diagrams.aws.security import IAM, KMS
from diagrams.aws.ml import PyTorchOnAWS
from diagrams.aws.database import MongoDB
from diagrams.saas.cdn import Cloudflare
from diagrams.saas.chat import Slack
from diagrams.saas.crm import Zendesk
from diagrams.saas.logging import Datadog
from diagrams.programming.framework import Flask
from diagrams.generic.os import Ubuntu
from diagrams.ibm.blockchain import HyperledgerFabric
from diagrams.ibm.data import MongoDB
from diagrams.azure.database import CosmosDB
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import PyTorchOnAWS
from diagrams.aws.ml import SageMaker
from diagrams.azure.compute import AKS
from diagrams.aws.network import VPC
from diagrams.aws.security import IAM, KMS
from diagrams.aws.storage import S3
from diagrams.aws.integration import SQS
from diagrams.aws.integration import SNS
from diagrams.aws.integration import MQ
from diagrams.aws.ml import SageMaker
from diagrams.aws.compute import EC2
from diagrams.aws.database import Elasticsearch
from diagrams.aws.blockchain import Blockchain
from diagrams.azure.compute import AzureCompute
from diagrams.azure.identity import AzureIdentity
from diagrams.k8s.controlplane import K8S
from diagrams.aws.network import VPC
from diagrams.aws.security import IAM, KMS
from diagrams.aws.ml import PyTorchOnAWS
from diagrams.aws.database import MongoDB
from diagrams.saas.cdn import Cloudflare
from diagrams.saas.chat import Slack
from diagrams.saas.crm import Zendesk
from diagrams.saas.logging import Datadog
from diagrams.programming.framework import Flask
from diagrams.generic.os import Ubuntu
from diagrams.ibm.blockchain import HyperledgerFabric
from diagrams.ibm.data import MongoDB
from diagrams.azure.database import CosmosDB
from diagrams.aws.ml import SageMaker
from diagrams.aws.ml import PyTorchOnAWS
from diagrams.aws.ml import SageMaker
from diagrams.azure.compute import AKS
from diagrams.aws.network import VPC
from diagrams.aws.security import IAM, KMS
from diagrams.aws.storage import S3
from diagrams.aws.integration import SQS
from diagrams.aws.integration import SNS
from diagrams.aws.integration import MQ

d = Diagram("Zilgraph Architecture", show=False)

# Blockchain Layer
blockchain = Component(Blockchain, label="Blockchain Layer", color="#1a5276")
zilnode = Component(Node, label="Zilliqa Node", color="#2c3e50")
zilcrawler = Component(Node, label="Zilcrawler", color="#34495e")
zilcrawl = Component(Node, label="Zilcrawl", color="#34495e")
zillog = Component(Node, label="Zillog", color="#34495e")

# Storage & Aggregation Layer
es = Component(Elasticsearch, label="Elasticsearch", color="#2c3e50")
mongo = Component(MongoDB, label="MongoDB", color="#2c3e50")
zilgraph_json = Component(Node, label="Zilgraph JSON", color="#34495e")

# Presentation Layer
bokeh = Component(Node, label="Bokeh", color="#2c3e50")
bootstrap = Component(Node, label="Bootstrap 3.3.7", color="#2c3e50")
fontawesome = Component(Node, label="Font Awesome 4.7.0", color="#2c3e50")
customcss = Component(Node, label="Custom CSS", color="#2c3e50")

# Flask Entry Point
flask_app = Component(Flask, label="Flask Entry Point", color="#2c3e50")

# Web Infrastructure
nginx = Component(Node, label="Nginx Reverse Proxy", color="#2c3e50")

# Data Flow
edge1 = Edge(blockchain, zilnode, color="#5d6d7e")
edge2 = Edge(blockchain, zilcrawler, color="#5d6d7e")
edge3 = Edge(blockchain, zilcrawl, color="#5d6d7e")
edge4 = Edge(blockchain, zillog, color="#5d6d7e")
edge5 = Edge(zilcrawler, es, color="#5d6d7e")
edge6 = Edge(zilcrawl, es, color="#5d6d7e")
edge7 = Edge(zillog, mongo, color="#5d6d7e")
edge8 = Edge(mongo, es, color="#5d6d7e")
edge9 = Edge(es, bij, color="#5d6d7e")
edge10 = Edge(bokeh, flask_app, color="#5d6d7e")
edge11 = Edge(bokeh, nginx, color="#5d6d7e")
edge12 = Edge(flask_app, nginx, color="#5d6d7e")
edge13 = Edge(nginx, dokku, color="#5d6d7e")
edge14 = Edge(zilgraph_json, flask_app, color="#5d6d7e")
edge15 = Edge(zilgraph_json, mongo, color="#5d6d7e")

# Labels
edge16 = Edge(es, mongo, color="#5d6d7e")
edge17 = Edge(zilgraph_json, es, color="#5d6d7e")
edge18 = Edge(es, flask_app, color="#5d6d7e")

# Additional nodes
zilswap = Component(Node, label="Zilswap", color="#34495e")
zillog_db = Component(Node, label="Zillog DB", color="#34495e")
zilcrawl_db = Component(Node, label="Zilcrawl DB", color="#34495e")

# Additional connections
edge19 = Edge(zilcrawl_db, es, color="#5d6d7e")
edge20 = Edge(zillog_db, mongo, color="#5d6d7e")
edge21 = Edge(zilswap, flask_app, color="#5d6d7e")

# Additional nodes
zilgraph = Component(Node, label="Zilgraph Dashboard", color="#2c3e50")
pie = Component(Node, label="Pie Dashboard", color="#2c3e50")
table = Component(Node, label="Table Dashboard", color="#2c3e50")

# Additional connections
edge22 = Edge(es, zilgraph, color="#5d6d7e")
edge23 = Edge(es, pie, color="#5d6d7e")
edge24 = Edge(es, table, color="#5d6d7e")

# Additional nodes
zilswap = Component(Node, label="Zilswap", color="#34495e")
zillog = Component(Node, label="Zillog", color="#34495e")
zilcrawl = Component(Node, label="Zilcrawl", color="#34495e")

# Additional connections
edge25 = Edge(zilswap, flask_app, color="#5d6d7e")
edge26 = Edge(zillog, flask_app, color="#5d6d7e")
edge27 = Edge(zilcrawl, flask_app, color="#5d6d7e")

# Additional nodes
zilgraph = Component(Node, label="Zilgraph Dashboard", color="#2c3e50")
pie = Component(Node, label="Pie Dashboard", color="#2c3e50")
table = Component(Node, label="Table Dashboard", color="#2c3e50")

# Additional connections
edge28 = Edge(zilgraph, flask_app, color="#5d6d7e")
edge29 = Edge(pie, flask_app, color="#5d6d7e")
edge30 = Edge(table, flask_app, color="#5d6d7e")

d.show()