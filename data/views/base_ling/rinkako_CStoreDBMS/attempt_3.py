from diagrams import Diagram, Node, Edge
from diagrams.aws.general import Client, General
from diagrams.aws.compute import EC2, ELB, S3, Lambda
from diagrams.aws.network import VPC, VPCFlowLogs, VPCPeering, VPCRouter
from diagrams.aws.security import IAM, KMS, S3, WAF
from diagrams.aws.database import RDS, DynamoDB, Aurora
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare
from diagrams.aws.ml import SageMaker, Rekognition
from diagrams.aws.management import CloudWatch, CloudTrail
from diagrams.aws.integration import SNS, SQS, MQ
from diagrams.aws.security import Shield, GuardDuty
from diagrams.aws.storage import S3, EBS, EFS, Glacier
from diagrams.aws.compute import Fargate, Lightsail
from diagrams.aws.network import NLB, ELBClassic, ELBNetwork, VPCPeering, VPCFlowLogs, VPCRouter, NATGateway, RouteTable, VPCustomerGateway
from diagrams.aws.database import RDSInstance, DynamoDB, AuroraInstance
from diagrams.alibabacloud.compute import ECS, SLB
from diagrams.alibabacloud.network import VPC, VPCustomerGateway
from diagrams.azure.compute import AKS, VM, ContainerApps
from diagrams.azure.identity import IAM as AzureIAM
from diagrams.azure.database import CosmosDB, SQL
from diagrams.azure.ml import SageMaker
from diagrams.gcp.compute import GKE, GCE, CloudFunctions
from diagrams.k8s.controlplane import K8S, KProxy, Kubelet
from diagrams.k8s.storage import PVC, PV
from diagrams.onprem.queue import Kafka, RabbitMQ
from diagrams.onprem.database import PostgreSQL, MySQL
from diagrams.onprem.inmemory import Redis, Hazelcast
from diagrams.onprem.logging import Fluentd, Prometheus
from diagrams.programming.framework import Django, Flask, NodeJS
from diagrams.programming.language import Python, Java, Go
from diagrams.programming.flowchart import Merge, Sort
from diagrams.saas.cdn import Cloudflare

with Diagram("CStoreDBMS", show=False) as d:
    d.src = "CStoreDBMS"
    d.width = 1920
    d.height = 1080

    # Parsing & Query Engine Layer
    d.add(Node("Lexical Analyzer (SSQL)", fillcolor="#E3F2FD", color="#1565C0"))
    d.add(Node("Syntax Parser (LL(1))", fillcolor="#E3F2FD", color="#1565C0"))
    d.add(Node("Semantic Analysis (Pile)", fillcolor="#FFEBEE", color="#C62828"))

    # Execution Engine Layer
    d.add(Node("DBCProxy", fillcolor="#FFF3E0", color="#E65100"))
    d.add(Node("DBController", fillcolor="#FFF3E0", color="#E65100"))

    # Persistence Layer
    d.add(Node("FileManager", fillcolor="#E8F5E9", color="#2E7D32"))
    d.add(Node("DBAllocator", fillcolor="#E8F5E9", color="#2E7D32"))
    d.add(Node("DBLock", fillcolor="#E8F5E9", color="#2E7D32"))

    # Data Layer
    d.add(Node("DBTable", fillcolor="#F3E5F5", color="#7B1FA2"))
    d.add(Node("DBDatabase", fillcolor="#F3E5F5", color="#7B1FA2"))

    # Transaction & Connection
    d.add(Node("DBTransaction", fillcolor="#ECEFF1", color="#37474F"))
    d.add(Node("DBConnectionPool", fillcolor="#ECEFF1", color="#37474F"))

    # Internal In-Memory Structures
    d.add(Node("DBTable", fillcolor="#FFF8E1", color="#FF8F00"))
    d.add(Node("DBCProxy", fillcolor="#FFF8E1", color="#FF8F00"))

    # Data Storage
    d.add(Node("Disk Persistence (.db)", fillcolor="#ECEFF1", color="#37474F"))
    d.add(Node("Columnar Data (.db)", fillcolor="#ECEFF1", color="#37474F"))
    d.add(Node("Temporary Sorted Files", fillcolor="#ECEFF1", color="#37474F"))

    # Query Processing Pipeline
    d.add(Node("Input → Lexical Analysis → Syntax Parsing → Semantic Analysis → IR → Execution", fillcolor="#F5F5F5", color="#616161"))

    # Compilation & Optimization
    d.add(Node("Constant Folding", fillcolor="#FFF3E0", color="#E65100"))
    d.add(Node("Copy Propagation", fillcolor="#FFF3E0", color="#E65100"))
    d.add(Node("RPN Conversion", fillcolor="#FFF3E0", color="#E65100"))

    # Compression & Sorting
    d.add(Node("Run-Length Encoding", fillcolor="#E3F2FD", color="#1565C0"))
    d.add(Node("Delta Encoding", fillcolor="#E3F2FD", color="#1565C0"))
    d.add(Node("External Sorting", fillcolor="#E3F2FD", color="#1565C0"))

    # Joins
    d.add(Node("Nested-Loop Join", fillcolor="#F3E5F5", color="#7B1FA2"))
    d.add(Node("Pointer-Based Merge", fillcolor="#F3E5F5", color="#7B1FA2"))

    # Concurrency Control
    d.add(Node("Mutex (queueMutex)", fillcolor="#ECEFF1", color="#37474F"))
    d.add(Node("Row-Level Locks", fillcolor="#ECEFF1", color="#37474F"))
    d.add(Node("Table-Level Locks", fillcolor="#ECEFF1", color="#37474F"))

    # Design Patterns
    d.add(Node("Singleton", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Bridge Pattern", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Strategy Pattern", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Observer Pattern", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Factory Pattern", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Composite Pattern", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Visitor Pattern", fillcolor="#C8E6C9", color="#2E7D32"))
    d.add(Node("Proxy Pattern", fillcolor="#C8E6C9", color="#2E7D32"))

    # Security
    d.add(Node("DBLock", fillcolor="#ECEFF1", color="#37474F"))
    d.add(Node("SecurityCenter", fillcolor="#FFEBEE", color="#C62828"))
    d.add(Node("Shield", fillcolor="#FFEBEE", color="#C62828"))
    d.add(Node("GuardDuty", fillcolor="#FFEBEE", color="#C62828"))

    # External Systems
    d.add(Node("Cloud Services", fillcolor="#E3F2FD", color="#1565C0"))
    d.add(Node("Cloud Infrastructure", fillcolor="#E3F2FD", color="#1565C0"))
    d.add(Node("External Databases", fillcolor="#E3F2FD", color="#1565C0"))

    # Arrows and connections
    d.add(Edge(d["Lexical Analyzer (SSQL)"], d["Syntax Parser (LL(1))"]))
    d.add(Edge(d["Syntax Parser (LL(1))"], d["Semantic Analysis (Pile)"]))
    d.add(Edge(d["Semantic Analysis (Pile)"], d["DBCProxy"]))
    d.add(Edge(d["DBCProxy"], d["DBController"]))
    d.add(Edge(d["DBController"], d["FileManager"]))
    d.add(Edge(d["DBController"], d["DBAllocator"]))
    d.add(Edge(d["DBController"], d["DBLock"]))
    d.add(Edge(d["DBController"], d["DBTransaction"]))
    d.add(Edge(d["DBController"], d["DBConnectionPool"]))
    d.add(Edge(d["DBConnectionPool"], d["DBTransaction"]))
    d.add(Edge(d["DBTransaction"], d["DBTable"]))
    d.add(Edge(d["DBTable"], d["Disk Persistence (.db)"]))
    d.add(Edge(d["DBTable"], d["Columnar Data (.db)"]))
    d.add(Edge(d["DBTable"], d["Temporary Sorted Files"]))
    d.add(Edge(d["DBTable"], d["DBDatabase"]))
    d.add(Edge(d["DBTable"], d["DBTable"]))
    d.add(Edge(d["DBCProxy"], d["DBTable"]))
    d.add(Edge(d["DBTable"], d["Query Processing Pipeline"]))
    d.add(Edge(d["DBTable"], d["Compression & Sorting"]))
    d.add(Edge(d["DBTable"], d["Joins"]))
    d.add(Edge(d["DBTable"], d["Concurrency Control"]))
    d.add(Edge(d["DBTable"], d["Design Patterns"]))
    d.add(Edge(d["DBTable"], d["Security"]))
    d.add(Edge(d["DBTable"], d["External Systems"]))