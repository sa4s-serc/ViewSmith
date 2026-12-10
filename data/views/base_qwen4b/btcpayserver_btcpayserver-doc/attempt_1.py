from diagrams import CL, Cloud, Server, Database, Process, Network, Shape
from diagrams.aws.general import Client, Server as AWS_Server, Cloud as AWS_Cloud
from diagrams.onprem.network import Nginx, HAProxy
from diagrams.onprem.container import Docker
from diagrams.gcp.compute import GKE
from diagrams.azure.compute import AppServices, AppServicesCertificates
from diagrams.programming.framework import Vue, NodeJS
from diagrams.programming.language import Bash, CSharp
from diagrams.onprem.database import PostgreSQL
from diagrams.onprem.queue import RabbitMQ
from diagrams.onprem.gitops import ArgoCD
from diagrams.aws.security import CertificateAuthority
from diagrams.onprem.iac import Terraform
from diagrams.programming.flowchart import StartEnd, Decision, Process as Flow_Process
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.onprem.vcs import Github
from diagrams.onprem.vcs import Gitlab

# Define components based on BTCPay Server Docs Architecture
# Clients and Operators
client_operator = Shape("Operator (User)", color="#3F51B5", shape="roundedBox")
client_merchant = Shape("Merchant (User)", color="#3F51B5", shape="roundedBox")

# Core BTCPay Components
btcpay_server = Server("BTCPay Server", color="#5C6BC0", fillcolor="#5C6BC0")
btcpay_api = Shape("Greenfield API", color="#00BCD4", shape="roundedBox")
btcpay_plugin = Shape("Plugins (C#)", color="#795548", shape="roundedBox")

# Blockchain Layer
bitcoin_core = Server("Bitcoin Core", color="#4CAF50", fillcolor="#4CAF50")
nbxplorer = Server("NBXplorer", color="#4CAF50", fillcolor="#4CAF50")
lightning_node = Shape("Lightning Node (LND/CLN)", color="#FFC107", shape="roundedBox")

# Storage and Infrastructure
postgres = Database("PostgreSQL", color="#2196F3", fillcolor="#2196F3")
vault = Shape("File Vault (Private Keys)", color="#9E9E9E", shape="roundedBox")
docker = Docker("Docker Container", color="#F44336", fillcolor="#F44336")

# External Repositories (Dynamic Content)
external_repo = Shape("External Repos (WooCommerce, Shopify, etc.)", color="#FF9800", shape="roundedBox")
vuepress = Shape("VuePress Static Site Gen", color="#00BCD4", shape="roundedBox")
setup_script = Process("setup-deps.sh", color="#E91E63", shape="roundedBox")

# CI/CD and Build
argocd = ArgoCD("ArgoCD (CI/CD)", color="#00BCD4", fillcolor="#00BCD4")
github_ci = Github("GitHub Actions")
terraform = Terraform("Terraform (IaC)", color="#5C6BC0", fillcolor="#5C6BC0")

# Observability
prometheus = Prometheus("Prometheus", color="#FF5722", fillcolor="#FF5722")
grafana = Grafana("Grafana", color="#FF5722", fillcolor="#FF5722")

# Diagram Layout and Connections
diagram = CL("BTCPay Server Documentation Architecture", scale=1.2)

# Client Layer
diagram += client_operator >> btcpay_server
diagram += client_merchant >> btcpay_server

# Core BTCPay Stack
diagram += btcpay_server >> btcpay_api
diagram += btcpay_server >> btcpay_plugin
diagram += btcpay_server >> postgres

# Blockchain Dependencies
diagram += btcpay_server >> bitcoin_core
diagram += btcpay_server >> nbxplorer
diagram += btcpay_server >> lightning_node

# Storage and Virtualization
diagram += btcpay_server >> docker
diagram += docker >> vault

# Documentation and Build Pipeline
diagram += external_repo >> setup_script
diagram += setup_script >> vuepress
diagram += vuepress >> external_repo

# CI/CD Integration
diagram += github_ci >> argocd
diagram += argocd >> docker
diagram += argocd >> terraform
diagram += terraform >> docker

# Observability
diagram += btcpay_server >> prometheus
diagram += prometheus >> grafana

# Code and Language Stack
diagram += btcpay_plugin >> CSharp
diagram += btcpay_plugin >> Bash

# Add Flowchart for Startup Dependencies (Service Layering)
diagram += StartEnd("Service Start") >> bitcoin_core
diagram += bitcoin_core >> nbxplorer
diagram += nbxplorer >> btcpay_server

# Add Flowchart for Troubleshooting Escalation
diagram += StartEnd("Troubleshooting") >> postgres
diagram += postgres >> Decision("Reproduce?")
diagram += Decision("Reproduce?") >> ["Yes", "No"]
diagram += Decision("No") >> Grafana
diagram += Decision("Yes") >> btcpay_server

# Render
diagram.render(filename="btcpay_arch_view")