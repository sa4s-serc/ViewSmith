import diagrams

from diagrams import Diagram, Edge
from diagrams.aws.general import Client
from diagrams.generic.compute import Rack
from diagrams.programming.framework import Angular
from diagrams.programming.language import JavaScript, NodeJS
from diagrams.onprem.analytics import Grafana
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
    direction = "LR"
    outformat = "png"

    def __init__(self, name):
        super().__init__("architecture", name, filename="cds_architecture")

    # Layer 1: Identity
    client = Client("Mobile / Web Client (End User)")

    oidc = NodeJS("Mock OIDC Provider\n(node-oidc-provider)")

    # Layer 2: Security
    oidc_proxy = NodeJS("Core OIDC Proxy\n(~80 policies, PAR, HoK, mTLS)")

    consent = NodeJS("CDS-ConsentMgmtWithKVM\n(KVM: Consents)")

    # Layer 3: Business
    products = NodeJS("CDS-Products")
    accounts = NodeJS("CDS-Accounts")
    transactions = NodeJS("CDS-Transactions")
    discovery = NodeJS("CDS-Discovery")

    # Dynamic Client Registration
    dcr_proxy = NodeJS("CDS-DynamicClientRegistration")
    mock_cdr = NodeJS("Mock CDR Register\n(SSAs + JWKS)")
    mock_adr = NodeJS("Mock ADR Client")

    # Admin & Metrics
    admin = NodeJS("CDS-Admin\n(mock/fallback metrics)")
    admin_real = NodeJS("CDS-AdminWithRealMetrics\n(live collector)")

    # Shared flows
    shared_flows = NodeJS("Shared Flows Library\n(Node.js shared flows)")

    # Metrics service
    metrics_service = NodeJS("Metrics Service\n(Express + BigQuery)")

    # Data stores
    kvm = Redis("Apigee KVM\n(secrets, JWKS, consents)")
    datastore = Datastore("Cloud Datastore\n(cds_metrics)")
    bigquery = Blank("BigQuery")

    # Deployment
    deploy = NodeJS("setup/*.sh\n(deploy/undeploy scripts)")

    # Build identity layer
    client >> SharedEdge("OIDC auth") >> oidc
    oidc >> SharedEdge("token issuance") >> oidc_proxy

    # Consent management chain
    oidc_proxy >> SharedEdge("redirects consent") >> consent

    # Business APIs consume security
    oidc_proxy >> SharedEdge("auth via HoK/mTLS") >> products
    oidc_proxy >> SharedEdge("auth via HoK/mTLS") >> accounts
    oidc_proxy >> SharedEdge("auth via HoK/mTLS") >> transactions
    oidc_proxy >> SharedEdge("auth via HoK/mTLS") >> discovery

    # DCR flow
    client >> SharedEdge("DCR") >> mock_cdr
    mock_cdr >> SharedEdge("JWKS/SSAs") >> dcr_proxy
    oidc_proxy >> SharedEdge("JWKS verification") >> mock_adr
    dcr_proxy >> SharedEdge("admin APIs") >> deploy

    # Admin & metrics
    admin >> SharedEdge("metrics") >> metrics_service
    admin_real >> SharedEdge("live metrics") >> metrics_service
    metrics_service >> SharedEdge("store aggregates") >> datastore

    # Shared flows consumed by proxies
    shared_flows >> SharedEdge("FC-* calls") >> oidc_proxy
    shared_flows >> SharedEdge("FC-* calls") >> products
    shared_flows >> SharedEdge("FC-* calls") >> accounts
    shared_flows >> SharedEdge("FC-* calls") >> transactions
    shared_flows >> SharedEdge("FC-* calls") >> discovery
    shared_flows >> SharedEdge("FC-* calls") >> consent
    shared_flows >> SharedEdge("FC-* calls") >> dcr_proxy

    # KVM backing
    oidc_proxy >> SharedEdge("KVM reads") >> kvm
    consent >> SharedEdge("KVM stores") >> kvm

    # Metrics -> BigQuery
    metrics_service >> SharedEdge("BigQuery API") >> bigquery

    # Deployment orchestrates all
    deploy >> SharedEdge("deploys proxies") >> oidc_proxy
    deploy >> SharedEdge("deploys proxies") >> products
    deploy >> SharedEdge("deploys proxies") >> accounts
    deploy >> SharedEdge("deploys proxies") >> transactions
    deploy >> SharedEdge("deploys proxies") >> discovery
    deploy >> SharedEdge("creates KVMs") >> kvm
    deploy >> SharedEdge("seeds KVMs") >> kvm

    # Registry
    admin >> SharedEdge("SC-* Admin APIs") >> Rack("Apigee Admin API")


def SharedEdge(label):
    return Edge(label)


ArchitectureDiagrams("identity")
ArchitectureDiagrams("security")
ArchitectureDiagrams("business")
ArchitectureDiagrams("admin")
ArchitectureDiagrams("observability")
ArchitectureDiagrams("deployment")