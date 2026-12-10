from diagrams import Network, Box
from diagrams.aws.general import Client
from diagrams.onprem.network import Nginx, HAProxy
from diagrams.onprem.container import Docker
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.vcs import Github
from diagrams.programming.language import CSharp
from diagrams.programming.framework import Vue
from diagrams.programming.flowchart import StartEnd, Decision, Process
from diagrams.onprem.monitoring import Prometheus, Grafana

# Define Nodes
client = Client("Merchant/Operator")
nginx = Nginx("Reverse Proxy / Load Balancer")
docker = Docker("BTCPay Docker Swarm")
postgres = PostgreSQL("PostgreSQL DB")
rabbitmq = RabbitMQ("Message Queue")
prometheus = Prometheus("Prometheus Metrics")
grafana = Grafana("Grafana Dashboard")
github = Github("GitHub Source Repo")
vuepress = Shape("VuePress Static Gen")
setup_script = Process("setup-deps.sh")
external_repos = Shape("External Plugins (Shopify, Woo, etc.)")
bitcoin_core = Shape("Bitcoin Core Node")
nbxplorer = Shape("NBXplorer")
lightning_node = Shape("Lightning Node (LND/CLN)")
csharp_code = CSharp("C# Plugin Code")

# Define Components
start_service = StartEnd("Service Start")
decision_troubleshoot = Decision("Troubleshoot?")

# Connections and Relationships
# Client to Infrastructure
client >> nginx
nginx >> docker
docker >> postgres
docker >> rabbitmq
docker >> bitcoin_core
docker >> nbxplorer
docker >> lightning_node

# Internal BTCPay Dependencies
docker >> postgres
docker >> rabbitmq
docker >> csharp_code

# Build Pipeline
github >> setup_script
setup_script >> vuepress
vuepress >> external_repos

# Observability
docker >> prometheus
prometheus >> grafana

# Startup Dependencies
start_service >> bitcoin_core
bitcoin_core >> nbxplorer
nbxplorer >> docker

# Troubleshooting Escalation
decision_troubleshoot >> postgres
decision_troubleshoot >> "Logs"
decision_troubleshoot >> "Community"

# Render
diagram = Network("BTCPay Server Documentation Architecture", scale=0.8)
diagram += client
diagram += nginx
diagram += docker
diagram += postgres
diagram += rabbitmq
diagram += prometheus
diagram += grafana
diagram += github
diagram += vuepress
diagram += external_repos
diagram += bitcoin_core
diagram += nbxplorer
diagram += lightning_node
diagram += csharp_code
diagram += start_service
diagram += decision_troubleshoot
diagram += "Logs"
diagram += "Community"

diagram.render(filename="btcpay_arch_view")