from diagrams import Cluster, Diagram, Node
from diagrams.aws.general import Client
from diagrams.programming.framework import Spring
from diagrams.programming.language import Java
from diagrams.onprem.network import Nginx
from diagrams.onprem.network import Consul
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.database import Cassandra
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.queue import Kafka
from diagrams.onprem.storage import S3
from diagrams.programming.pattern import Model
from diagrams.programming.pattern import View
from diagrams.programming.pattern import Controller
from diagrams.programming.pattern import Repository
from diagrams.onprem.network import LoadBalancer
from diagrams.onprem.network import Firewall
from diagrams.onprem.vcs import Github
from diagrams.onprem.ci import Jenkins

diagram = Diagram("leekoko_Java-Web Architecture", show=False)

# Presentation Layer
diagram += Client("Browser", shape="ellipse")
diagram += Cluster("Frontend & Load Balancing", [
    Node("Nginx", "onprem.network.Nginx"),
    Node("Load Balancer", "onprem.network.LoadBalancer")
])

# Application Layer (Monorepo Modules)
app_cluster = Cluster("Application Modules (SourceCode/)", [
    Node("BookSys (MVC)", "programming.pattern.MVC"),
    Node("OnlineMall (E-commerce)", "programming.pattern.MVC"),
    Node("Crawler (Scraping)", "programming.language.Java"),
    Node("RobotChat (WebSocket)", "programming.framework.Spring"),
    Node("shiroweb (Security)", "programming.pattern.Facade"),
    Node("adaptive-loadbalance (Dubbo)", "programming.framework.Dubbo")
])

# Integration Layer
int_cluster = Cluster("Infrastructure & Middleware", [
    Node("Consul", "onprem.network.Consul"),
    Node("Redis", "onprem.inmemory.Redis"),
    Node("Kafka", "onprem.queue.Kafka"),
    Node("Cassandra", "onprem.database.Cassandra"),
    Node("PostgreSQL", "onprem.database.PostgreSQL"),
    Node("S3", "onprem.storage.S3")
])

# Build & CI/CD
ci_cluster = Cluster("DevOps & Build Pipeline", [
    Node("Github", "onprem.vcs.Github"),
    Node("Jenkins", "onprem.ci.Jenkins"),
    Node("Maven", "programming.framework.Maven")
])

# Documentation Layer
doc_cluster = Cluster("Knowledge Base", [
    Node("doc/ (Foundations)", "custom.Documentation"),
    Node("knowDoc/ (Patterns)", "custom.Documentation"),
    Node("proDoc/ (Case Studies)", "custom.Documentation"),
    Node("badGenius (Debugging)", "custom.Artifact")
])

diagram += Client("Browser")
diagram += app_cluster
diagram += int_cluster
diagram += ci_cluster
diagram += doc_cluster

# Connections
diagram += Client("Browser") -> app_cluster
diagram += app_cluster -> int_cluster
diagram += int_cluster -> app_cluster
diagram += ci_cluster -> app_cluster
diagram += doc_cluster -> app_cluster
diagram += doc_cluster -> int_cluster

diagram.render()