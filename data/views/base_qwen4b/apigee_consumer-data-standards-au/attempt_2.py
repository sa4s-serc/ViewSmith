from diagrams import Cluster, Cloud, Node, Graph, Edge, EdgeStyle, GraphStyle
from diagrams.gcp.api import Apigee
from diagrams.gcp.compute import ComputeEngine
from diagrams.gcp.database import Datastore
from diagrams.gcp.network import CDN
from diagrams.gcp.ml import AIPlatform
from diagrams.gcp.analytics import BigQuery
from diagrams.onprem.queue import RabbitMQ
from diagrams.programming.language import NodeJS, Python, Bash
from diagrams.programming.framework import Angular
from diagrams.programming.flowchart import Process, Loop, Decision
from diagrams.generic.generic import Cloud as GenericCloud
from diagrams.saas.identity import Auth0
from diagrams.onprem.inmemory import Redis
from diagrams.elastic.elasticsearch import Elasticsearch
from diagrams.programming.flowchart import StartEnd
from diagrams.onprem.database import Cassandra

# Define custom styles for nodes
ApigeeNode = Node("Apigee Environment", style="fill:#f2d222", shape="cloud")
ProxyNode = Node("Proxy", shape="box", style="fill:#e0e0e0")
SharedFlowNode = Node("Shared Flow", shape="cylinder", style="fill:#d4e6f1")
MockNode = Node("Mock Service", shape="box", style="fill:#ffccaa")
DbNode = Node("Datastore", shape="cylinder", style="fill:#a8d5e2")
MetricsNode = Node("Metrics Service", shape="box", style="fill:#ffadad")
IdpNode = Node("OIDC Mock Provider", shape="box", style="fill:#c6e6ff")
ClientNode = Node("Data Recipient App", shape="box", style="fill:#ffe082")
BankNode = Node("Data Holder (Bank)", shape="box", style="fill:#d1e7dd")
CacheNode = Node("Lookup Cache", shape="box", style="fill:#e2e2e2")
KvmNode = Node("Key-Value Map (KVM)", shape="box", style="fill:#e2f0cb")

# Create a directed graph for the Apigee CDS Architecture
G = Graph("Apigee CDS Australia Reference Implementation", direction="TD", nodefontcolor="#333", edgefontcolor="#333", graphstyle="fill=lightyellow")

# Add Nodes
graph_title = Node("Apigee CDS Australia Reference Implementation", style="fill:#f2d222", shape="note")
G.add(graph_title)

# Core Apigee Environment
apigee_env = Cluster("Apigee Environment",
    ApigeeNode,
    style="fill:#f2d222",
    nodefontcolor="#333"
)
G.add(apigee_env)

# External Clients
client_app = ClientNode
bank = BankNode
external_idp = IdpNode

# Apigee Proxies (Functional Modules)
auth_proxy = ProxyNode("authnz Proxy (Auth & Consent)")
banking_proxy = ProxyNode("banking Proxy (Accounts/Products)")
admin_proxy = ProxyNode("admin Proxy (Metrics/Metadata)")

# Shared Flows (Reusable Logic)
mtls_flow = SharedFlowNode("verify-mtls-and-hok")
ssa_flow = SharedFlowNode("validate-ssa")
token_flow = SharedFlowNode("manage-tokens-by-consent-id")
paginate_flow = SharedFlowNode("paginate-backend-response")
params_flow = SharedFlowNode("validate-request-params")
traffic_flow = SharedFlowNode("apply-traffic-thresholds")
shared_flows_cluster = Cluster("Shared Flows",
    mtls_flow, ssa_flow, token_flow, paginate_flow, params_flow, traffic_flow,
    style="fill:#d4e6f1",
    nodefontcolor="#333"
)

# Backend Services (Additional Solutions)
oidc_mock = IdpNode
metrics_svc = MetricsNode

# Infrastructure & Storage
datastore = DbNode
lookup_cache = CacheNode
kvm = KvmNode
redis_cache = RedisNode # Used for dynamic consent cache mentioned in logic
es_cluster = ElasticsearchNode # Used for metrics storage mentioned in logic

# Connections and Logic
# External Clients to Apigee
G.add((client_app, apigee_env, EdgeStyle("solid"), label="REST/OAuth2"))
G.add((bank, apigee_env, EdgeStyle("solid"), label="REST/OAuth2"))

# OIDC Mock Provider to Apigee (for hybrid auth demo)
G.add((external_idp, apigee_env, EdgeStyle("dashed"), label="OIDC Flow"))

# Apigee Proxies to Shared Flows
G.add((auth_proxy, shared_flows_cluster, EdgeStyle("solid"), label="Uses Shared Flows"))
G.add((banking_proxy, shared_flows_cluster, EdgeStyle("solid"), label="Uses Shared Flows"))
G.add((admin_proxy, shared_flows_cluster, EdgeStyle("solid"), label="Uses Shared Flows"))

# Shared Flows to Infrastructure (Metrics/Cache)
# Metrics Service queries Apigee Analytics (implied by Decoupled Observability)
G.add((metrics_svc, apigee_env, EdgeStyle("dashed"), label="Query Analytics API"))
G.add((metrics_svc, datastore, EdgeStyle("solid"), label="Persist to Datastore"))
G.add((metrics_svc, es_cluster, EdgeStyle("solid"), label="Store Metrics"))

# Admin Proxy to Shared Flows and Infrastructure
G.add((admin_proxy, shared_flows_cluster, EdgeStyle("solid"), label="Policy Use"))
G.add((admin_proxy, datastore, EdgeStyle("solid"), label="Metadata Update"))

# OAuth Flow Logic (Simplified)
# Auth Proxy to OIDC Mock for demonstration
G.add((auth_proxy, oidc_mock, EdgeStyle("dashed"), label="OIDC Flow"))
# Auth Proxy uses Shared Flows for Security
G.add((auth_proxy, mtls_flow, EdgeStyle("solid"), label="mTLS/HoK"))
G.add((auth_proxy, ssa_flow, EdgeStyle("solid"), label="DCR/SSA"))
G.add((auth_proxy, token_flow, EdgeStyle("solid"), label="Token Mgmt"))

# Banking Data Flow
G.add((banking_proxy, banking_proxy, EdgeStyle("solid"), label="Mock Data Injection"))
G.add((banking_proxy, shared_flows_cluster, EdgeStyle("solid"), label="Pagination/Validation"))

# Administration Flow
G.add((admin_proxy, admin_proxy, EdgeStyle("solid"), label="Metrics Aggregation"))

# Visualizing the "Mock-First" Strategy
G.add((banking_proxy, shared_flows_cluster, EdgeStyle("dashed"), label="PreFlow (Mock Data)"))

# Visualizing the "Lookup Cache" Pattern
G.add((auth_proxy, lookup_cache, EdgeStyle("solid"), label="Lookup Cache (Frontend)"))
G.add((auth_proxy, kvm, EdgeStyle("solid"), label="KVM (Persistent State)"))

# Visualizing the "Decoupled Observability"
G.add((admin_proxy, metrics_svc, EdgeStyle("dashed"), label="Trigger Metrics Query"))

# Styling the graph
G.style("fill=lightyellow", "nodefontcolor=black", "edgefontcolor=black")

# Add Legend
legend_title = Node("Architecture View Legend", shape="note")
legend_items = [
    Node("Apigee", style="fill:#f2d222"),
    Node("Proxy", style="fill:#e0e0e0"),
    Node("Shared Flow", style="fill:#d4e6f1"),
    Node("Service", style="fill:#ffadad"),
    Node("Mock", style="fill:#ffccaa"),
    Node("Metrics", style="fill:#a8d5e2")
]
G.add((legend_title, *legend_items))

# Final Graph Assembly
G += apigee_env
G += auth_proxy
G += banking_proxy
G += admin_proxy
G += shared_flows_cluster
G += oidc_mock
G += metrics_svc
G += datastore
G += lookup_cache
G += kvm
G += client_app
G += bank
G += external_idp

# Output the diagram
print(G.render_to_file("apigee_cds_architecture.png"))