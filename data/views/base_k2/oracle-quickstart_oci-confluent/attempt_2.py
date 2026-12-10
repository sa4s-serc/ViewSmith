from diagrams import Diagram, Edge

from diagrams.oci.compute import VirtualMachine
from diagrams.oci.network import Vcn, InternetGateway
from diagrams.oci.storage import ObjectStorageWhite
from diagrams.oci.database import AutonomousWhite
from diagrams.oci.security import VaultWhite
from diagrams.oci.network import SecurityLists
from diagrams.onprem.compute import Server
from diagrams.onprem.network import Internet
from diagrams.onprem.database import Zookeeper
from diagrams.onprem.queue import Kafka
from diagrams.onprem.iac import Terraform
from diagrams.oci.connectivity import Backbone
from diagrams.oci.devops import APIService, ResourceMgmt

with Diagram("Oracle Quickstart: Confluent Kafka on OCI", filename="kafka_oci_arch.png", show=False, direction="LR", outformat="png", graph_attr="splines=line"):
    # ---- Cloud Foundation / Network ----
    vcn = Vcn("OCI VCN with Security Rules\nports 22, 2181, 2888, 9092, 8081-8083, 8088, 9021")
    vcn << Edge(style="dashed", label="security rules") >> InternetGateway("OCI Internet Gateway")
    internet = Internet("Internet")

    # ---- Infrastructure Provisioning ----
    terraform = Terraform("Terraform\ninit / plan / apply")
    terraform << Edge(style="dashed") >> oci_vm = VirtualMachine("OCI Compute\nOracle Linux 7.6 VMs\n(community: 6 components)")

    # ---- Kafka Cluster Nodes ----
    zk = Zookeeper("ZooKeeper\n3 nodes\nport 2181")
    zk << Edge() >> Internet("ZooKeeper clients")
    brokers = [Kafka("Kafka Broker\nport 9092") for _ in range(3)]
    brokers[0] << Edge() >> zk
    schema_registry = Server("Schema Registry\n1 node\nport 8081")
    schema_registry << Edge() >> zk
    connect = [Kafka("Kafka Connect\nport 8083") for _ in range(2)]
    ksql = [Kafka("KSQL\nport 8088") for _ in range(2)]
    rest_proxy = [Kafka("REST Proxy\nports 8081-8082") for _ in range(2)]

    # Core dependency chain: ZK -> Brokers -> Schema Registry -> Connect/KSQL/REST
    for b in brokers:
        b << Edge() >> zk
    zk << Edge() >> schema_registry
    schema_registry << Edge() << brokers[0]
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
    jdbc_sink << Edge() >> AutonomousWhite("Autonomous Databases (ADW/ATP)")

    # ---- Cloud Foundation / Security ----
    vault = VaultWhite("OCI Vault\nwallet-based SSL")
    vault << Edge(style="dashed") >> jdbc_sink
    security_lists = SecurityLists("OCI Security Lists\nfirewall disabled - VCN rules only")

    # ---- External Connectivity ----
    internet << Edge(style="dashed") >> vcn
    internet << Edge(style="dashed", label="HTTPS / SSH") >> terraform
    backbone = Backbone("OCI Backbone Connectivity")
    vcn << Edge(style="dashed") >> backbone