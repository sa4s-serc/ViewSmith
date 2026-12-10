from diagrams import Diagram, Edge

from diagrams.oci.compute import (
    VirtualMachine,
    OCIR,
    ContainerEngine,
    Functions,
)
from diagrams.oci.network import Vcn, LoadBalancer, InternetGateway
from diagrams.oci.storage import Buckets, ObjectStorageWhite
from diagrams.oci.database import Autonomous, AutonomousWhite
from diagrams.oci.security import Vault, VaultWhite, EncryptionWhite
from diagrams.oci.monitoring import Alarm, HealthCheck
from diagrams.oci.devops import (
    APIService,
    APIServiceWhite,
    ResourceMgmt,
    ResourceMgmtWhite,
    APIGatewayWhite,
)
from diagrams.oci.governance import (
    Policies,
    PoliciesWhite,
    OCID,
)
from diagrams.onprem.compute import Server
from diagrams.onprem.network import Internet, Apache, Nginx
from diagrams.onprem.database import Zookeeper
from diagrams.onprem.network import Bind9
from diagrams.onprem.queue import Kafka
from diagrams.onprem.registry import Harbor
from diagrams.onprem.container import Containerd
from diagrams.onprem.logging import Fluentd
from diagrams.onprem.aggregator import Fluentd
from diagrams.onprem.workflow import NiFi
from diagrams.onprem.analytics import Superset
from diagrams.onprem.vcs import Github
from diagrams.onprem.iac import Terraform
from diagrams.onprem.auth import Dex
from diagrams.onprem.groupware import Nextcloud
from diagrams.onprem.etl import Embulk
from diagrams.onprem.db import Oracle
from diagrams.oci.connectivity import Backbone, CustomerDataCenter
from diagrams.oci.monitoring import Logs
from diagrams.oci.network import SecurityLists
from diagrams.onprem.network import HAProxy
from diagrams.onprem.database import PostgreSQL

with Diagram("Oracle Quickstart: Confluent Kafka on OCI", filename="kafka_oci_arch.png", show=False, direction="LR", outformat="png", graph_attr="splines=line"):
    # ---- Cloud Foundation / Network ----
    vcn = Vcn("OCI VCN with Security Rules\nports 22, 2181, 2888, 9092, 8081-8083, 8088, 9021")
    vcn << Edge(label="security groups / rules", style="dashed") >> Internet("Internet / SSH (22)")

    # ---- Infrastructure Provisioning ----
    terraform = Terraform("Terraform\ninit / plan / apply")
    terraform << Edge(style="dashed") >> oci_vm = VirtualMachine("OCI Compute\nOracle Linux 7.6 VMs\n(community: 6 components)")

    # ---- Kafka Cluster Nodes (per availability domain) ----
    zk = Zookeeper("ZooKeeper\n3 nodes\nport 2181")
    zk << Edge() >> Internet("ZooKeeper clients")
    brokers = [Kafka("Kafka Broker\nport 9092") for _ in range(3)]
    brokers[0] << Edge() >> zk
    zk << Edge() >> brokers[0]
    schema_registry = Zookeeper("Schema Registry\n1 node\nport 8081")
    schema_registry << Edge() >> zk
    connect = [Kafka("Kafka Connect\nport 8083") for _ in range(2)]
    ksql = [Kafka("KSQL\nport 8088") for _ in range(2)]
    rest_proxy = [Kafka("REST Proxy\nports 8081-8082") for _ in range(2)]
    control_center = Zookeeper("Control Center\n(Enterprise only)\nport 9021")

    # Core dependency chain: ZK -> Brokers -> Schema Registry -> Connect/KSQL/REST
    for b in brokers:
        b << Edge() >> zk
    zk << Edge() >> schema_registry
    schema_registry << Edge() >> zk
    for c in connect:
        c << Edge() >> brokers[0]
        c << Edge() >> schema_registry
    for k in ksql:
        k << Edge() >> brokers[0]
        k << Edge() >> schema_registry
    for r in rest_proxy:
        r << Edge() >> brokers[0]
        r << Edge() >> schema_registry

    # ---- Data Export Connectors ----
    jdbc_sink = Server("JDBC Sink Connector\nAutonomous DB (ADW/ATP)\nwallet-based SSL")
    s3_sink = Server("S3-Compatible Sink\nOCI Object Storage\nAWS creds via systemd")
    jdbc_sink << Edge() >> schema_registry
    s3_sink << Edge() >> brokers[0]
    s3_sink << Edge() >> ObjectStorageWhite("OCI Object Storage")
    jdbc_sink << Edge() >> AutonomousWhite("Autonomous Databases")

    # ---- Container / Registry / Observability ----
    harbor = Harbor("Harbor\nconnector images")
    containerd = Containerd("Containerd\nOCI Container Engine")
    ocir = OCIR("OCI Registry\n(pinned image OCIDs)")
    containerd << Edge() >> ocir
    harbor << Edge() >> ocir
    fluentd = Fluentd("Fluentd\nAvro converters + Schema Registry")

    # ---- CI/CD / IaC / Auth / Observability ----
    github = Github("GitHub\nterraform repo")
    dex = Dex("Dex\nSSO / auth")
    superset = Superset("Superset\nanalytics")
    grafana = Server("Grafana\nmetrics & logs")
    niFi = NiFi("NiFi\ndata pipelines")
    nextcloud = Nextcloud("Nextcloud\ncollaboration")
    embulk = Embulk("Embulk\nbulk ETL")

    # ---- OCI Management & Governance ----
    mgmt = ResourceMgmt("OCI Resource Management")
    mgmt << Edge(style="dashed") >> Terraform
    policies = Policies("OCI Policies\n(tenant / region pinned)")
    policies << Edge(style="dashed") >> terraform
    alarms = Alarm("OCI Alarms")
    alarms << Edge() >> zk
    alarms << Edge() << grafana
    healthcheck = HealthCheck("OCI Health Checks")
    healthcheck << Edge() << brokers[0]
    logs = Logs("OCI Logging")
    logs << Edge() << Fluentd

    # ---- Governance / Governance / Security ----
    ocid = OCID("OCI Governance")
    policies << Edge(style="dashed") >> ocid
    vault = VaultWhite("OCI Vault\nwallet-based SSL")
    vault << Edge(style="dashed") >> jdbc_sink
    encryption = EncryptionWhite("OCI Encryption")
    encryption << Edge(style="dashed") >> ObjectStorageWhite

    # ---- Enterprise API Services ----
    apigw = APIServiceWhite("OCI API Gateway")
    apigw << Edge() >> api_service = APIService("API Service")

    # ---- Enterprise (Enterprise Edition) ----
    control_center << Edge() << brokers[0]
    rest_proxy[0] << Edge() << control_center
    superset << Edge() << brokers[0]
    superset << Edge() << rest_proxy[0]

    # ---- Observability / Analytics ----
    grafana << Edge() << zk
    grafana << Edge() << brokers[0]
    superset << Edge() << schema_registry
    niFi << Edge() << brokers[0]
    nextcloud << Edge() << s3_sink
    embulk << Edge() << jdbc_sink
    superset << Edge() << superset

    # ---- Data flow to external systems ----
    jdbc_sink << Edge() >> Internet("Autonomous DB")
    s3_sink << Edge() << Internet("AWS S3-compatible")
    superset << Edge() << Internet("Web UI / Dashboards")
    nextcloud << Edge() << Internet("Collaboration")
    niFi << Edge() << Internet("Data Ingestion")
    embulk << Edge() << Internet("Bulk Load")