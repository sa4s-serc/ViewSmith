from diagrams import Box
from diagrams.onprem.network import Nginx, HAProxy
from diagrams.onprem.container import Docker, K8sCluster
from diagrams.onprem.database import PostgreSQL, RedisCache
from diagrams.onprem.queue import RabbitMQ, Kafka
from diagrams.onprem.vcs import Github
from diagrams.onprem.storage import S3
from diagrams.programming.language import CSharp, C
from diagrams.programming.framework import Vue
from diagrams.programming.flowchart import StartEnd, Decision

# Define Nodes
reverse_proxy = HAProxy("Reverse Proxy / Load Balancer")
docker_swarm = Docker("BTCPay Docker Swarm")
k8s_cluster = K8sCluster("Azure Kubernetes Cluster")
postgres = PostgreSQL("PostgreSQL (Data Layer)")
redis_cache = RedisCache("Redis (Cache Layer)")
rabbitmq = RabbitMQ("Message Queue")
kafka = Kafka("Kafka (Event Bus)")
s3 = S3("S3 (Static Assets / Backups)")

# Infrastructure Nodes
github = Github("GitHub Source Repository")
external_plugins = Shape("External Plugins (Shopify, Woo, etc.)")
bitcoin_core = Shape("Bitcoin Core Node")
nbxplorer = Shape("NBXplorer (Blockchain Index)")
lightning_node = Shape("Lightning Node (LND/CLN)")
csharp_plugins = CSharp("C# Plugin SDK")
c_source = C("Bitcoin Core Source Code")

# Build & CI/CD Nodes
setup_script = Process("setup-deps.sh")
vuepress = Shape("VuePress Static Site Gen")
build_pipeline = Shape("CI/CD Pipeline")

# Components
start_service = StartEnd("Service Start")
decision_troubleshoot = Decision("Troubleshoot?")

# Connections and Relationships
# Client to Infrastructure
reverse_proxy >> docker_swarm
reverse_proxy >> k8s_cluster

# Docker Swarm Architecture
docker_swarm >> postgres
docker_swarm >> redis_cache
docker_swarm >> rabbitmq
docker_swarm >> kafka
docker_swarm >> bitcoin_core
docker_swarm >> nbxplorer
docker_swarm >> lightning_node
docker_swarm >> csharp_plugins

# K8s Cluster Architecture
k8s_cluster >> postgres
k8s_cluster >> redis_cache
k8s_cluster >> rabbitmq
k8s_cluster >> kafka
k8s_cluster >> s3

# BTCPay Core Dependencies (Runtime)
postgres >> docker_swarm
redis_cache >> docker_swarm
rabbitmq >> docker_swarm
bitcoin_core >> docker_swarm
nbxplorer >> docker_swarm
lightning_node >> docker_swarm

# Build Pipeline
github >> setup_script
setup_script >> vuepress
vuepress >> external_plugins
github >> build_pipeline
build_pipeline >> docker_swarm
build_pipeline >> k8s_cluster
build_pipeline >> c_source

# Observability
docker_swarm >> rabbitmq
k8s_cluster >> rabbitmq

# Troubleshooting Escalation
decision_troubleshoot >> postgres
decision_troubleshoot >> rabbitmq
decision_troubleshoot >> "Community"

# Render
diagram = Box("BTCPay Server Documentation Architecture", scale=0.8)
diagram += reverse_proxy
diagram += docker_swarm
diagram += k8s_cluster
diagram += postgres
diagram += redis_cache
diagram += rabbitmq
diagram += kafka
diagram += s3
diagram += github
diagram += external_plugins
diagram += bitcoin_core
diagram += nbxplorer
diagram += lightning_node
diagram += csharp_plugins
diagram += c_source
diagram += setup_script
diagram += vuepress
diagram += build_pipeline
diagram += start_service
diagram += decision_troubleshoot

diagram.render(filename="btcpay_arch_view")