import diagrams

from diagrams import Diagram, Edge
from diagrams.aws.general import Client
from diagrams.generic.compute import Rack
from diagrams.programming.framework import Angular
from diagrams.programming.language import JavaScript, NodeJS
from diagrams.onprem.database import Cassandra
from diagrams.onprem.network import Nginx
from diagrams.onprem.vcs import Github
from diagrams.gcp.database import Datastore
from diagrams.aws.general import S3
from diagrams.onprem.inmemory import Redis
from diagrams.onprem.network import HAProxy
from diagrams.onprem.compute import Server
from diagrams.cloud import Cloud
from diagrams.generic.blank import Blank


class ArchitectureDiagrams(Diagram):
    title = "Australian CDS Open Banking Reference Implementation"
    show = True
    direction = "TB"
    outformat = "png"

    def __init__(self, name):
        super().__init__("architecture", name, filename="cds_architecture")

    # Layer 1: Identity
    client = Client("Mobile / Web Client\n(End User)")

    # Layer 2: Security
    oidc = NodeJS("Mock OIDC Provider\n(node-oidc-provider)")

    oidc_proxy = NodeJS("Core OIDC Proxy\n(PAR, HoK, mTLS, ~80 policies)")

    consent = NodeJS("CDS-ConsentMgmtWithKVM\n(KVM-backed consent store)")

    # Layer 3: Business
    products = NodeJS("CDS-Products")
    accounts = NodeJS("CDS-Accounts")
    transactions = NodeJS("CDS-Transactions")
    discovery = NodeJS("CDS-Discovery")

    # Dynamic Client Registration
    dcr_proxy = NodeJS("CDS-DynamicClientRegistration")
    mock_cdr = NodeJS("Mock CDR Register\n(issues SSAs + JWKS)")
    mock_adr = NodeJS("Mock ADR Client")

    # Admin & Metrics
    admin = NodeJS("CDS-Admin\n(mock/fallback metrics)")
    admin_real = NodeJS("CDS-AdminWithRealMetrics\n(live collector)")

    # Shared flows
    shared_flows = NodeJS("Shared Flows Library\n(~17 Node.js flow bundles)")

    # Metrics service
    metrics_service = NodeJS("Metrics Service\n(Express + BigQuery)")

    # Data stores
    kvm = Redis("Apigee Key-Value Maps\n(secrets, JWKS, consents, tokens)")
    datastore = Datastore("Cloud Datastore\n(cds_metrics)")
    bigquery = Blank("BigQuery\n(Apigee Analytics)")

    # Deployment
    deploy = NodeJS("setup/*.sh\n(deploy/undeploy scripts)")

    # Layer container
    identity_layer = Rack("Identity Layer")
    security_layer = Rack("Security Layer")
    business_layer = Rack("Business API Layer")
    admin_layer = Rack("Admin Layer")
    observability_layer = Rack("Observability Layer")

    # Build layers
    identity_layer.add(client)
    identity_layer.add(oidc)

    security_layer.add(oidc_proxy)
    security_layer.add(consent)

    business_layer.add(products)
    business_layer.add(accounts)
    business_layer.add(transactions)
    business_layer.add(discovery)

    admin_layer.add(admin)
    admin_layer.add(admin_real)

    observability_layer.add(metrics_service)

    Layer(identity_layer, kvm, "Identity & State")
    Layer(security_layer, shared_flows, "Security & Shared Flows")
    Layer(business_layer, kvm, "Business APIs")
    Layer(admin_layer, datastore, "Admin & Metrics")
    Layer(observability_layer, kvm, "Metrics Pipeline")

    # Client interactions
    client >> Edge(label="OIDC login\n(Hybrid Flow)") >> oidc
    client >> Edge(label="DCR requests") >> mock_cdr

    # Identity -> Security
    oidc >> Edge(label="JWT token issuance") >> oidc_proxy
    oidc >> Edge(label="JWKS / discovery\n(redacted IPs)", style="-") >> mock_adr

    # Consent chain
    oidc_proxy >> Edge(label="redirects consent") >> consent

    # Business APIs consume security
    oidc_proxy >> Edge(label="HoK + mTLS\nauth") >> products
    oidc_proxy >> Edge(label="HoK + mTLS\nauth") >> accounts
    oidc_proxy >> Edge(label="HoK + mTLS\nauth") >> transactions
    oidc_proxy >> Edge(label="HoK + mTLS\nauth") >> discovery

    # DCR flow
    dcr_proxy >> Edge(label="JWKS / SSA\nverification") >> mock_adr

    # Shared flows consumed by proxies
    for proxy in [oidc_proxy, consent, products, accounts, transactions, discovery, dcr_proxy]:
        shared_flows >> Edge(label="FC-* flow calls") >> proxy

    # KVM backing
    for proxy in [oidc_proxy, consent, products, accounts, transactions, discovery]:
        proxy >> Edge(label="KVM access", style="-") >> kvm

    # Admin & metrics
    admin >> Edge(label="SC-* Admin APIs") >> datastore
    admin_real >> Edge(label="live metrics\n(collector)") >> metrics_service
    metrics_service >> Edge(label="BigQuery API\n(8 parsers)") >> bigquery
    metrics_service >> Edge(label="addLogEntry") >> datastore

    # Deployment orchestrates
    deploy >> Edge(label="deploys proxies") >> oidc_proxy
    deploy >> Edge(label="deploys proxies") >> products
    deploy >> Edge(label="deploys proxies") >> accounts
    deploy >> Edge(label="deploys proxies") >> transactions
    deploy >> Edge(label="deploys proxies") >> discovery
    deploy >> Edge(label="deploys flows") >> shared_flows
    deploy >> Edge(label="creates + seeds KVMs") >> kvm
    deploy >> Edge(label="creates metrics store") >> datastore


def Layer(container, *members, label):
    container.label = label


ArchitectureDiagrams("architecture")
ArchitectureDiagrams("identity")
ArchitectureDiagrams("security")
ArchitectureDiagrams("business")
ArchitectureDiagrams("admin")
ArchitectureDiagrams("observability")
ArchitectureDiagrams("deployment")