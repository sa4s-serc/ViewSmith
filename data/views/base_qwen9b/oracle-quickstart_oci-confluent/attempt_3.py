from diagrams import Diagram, Cluster
from diagrams.aws.network import VPC, InternetGateway, Subnet
from diagrams.oci.compute import VirtualMachine
from diagrams.oci.storage import BlockStorage
from diagrams.oci.network import SecurityList
from diagrams.onprem.database import Zookeeper
from diagrams.onprem.messaging import Kafka
from diagrams.onprem.web import REST
from diagrams.onprem.iac import Terraform
from diagrams.programming.language import Shell
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.onprem.auth import OAuth2
from diagrams.custom import Custom
from diagrams import BoxStyle, Font

with Diagram("Oracle OCI Confluent Platform Architecture", show=False, direction="TB", font=Font(family="monospace")):

    # --- Infrastructure Layer ---
    with Cluster("1. Oracle Cloud Infrastructure (OCI)"):
        vcn = VPC("Virtual Cloud Network (VCN)")
        igw = InternetGateway("Internet Gateway")
        subnet = Subnet("Compute Subnet")
        sec_list = SecurityList("Security Lists")
        block_storage = BlockStorage("Block Volumes (RAID-0 / iSCSI)")
        
        # Network Connectivity
        igw >> vcn
        vcn >> subnet
        subnet >> sec_list
        subnet >> block_storage

    # --- Compute & Messaging Layer ---
    with Cluster("2. Confluent Cluster (VM.Standard)"):
        # Zookeeper Cluster
        zk_nodes = [VirtualMachine(f"Zookeeper Node {i+1}") for i in range(3)]
        
        # Kafka Brokers
        broker_nodes = [VirtualMachine(f"Kafka Broker {i+1}") for i in range(3)]
        
        # Services
        rest_proxy = REST("Kafka REST Proxy")
        connect = Custom("Confluent Connect", css="fill:#fff")
        schema_reg = Custom("Schema Registry", css="fill:#fff")
        ksql = Custom("KSQL Server", css="fill:#fff")
        
        # Enterprise Only
        control_center = Custom("Control Center", css="fill:#f0f0f0", margin_bottom="10px")
        
        # Internal Zookeeper Consensus (Quorum)
        for i, node in enumerate(zk_nodes[:-1]):
            node >> zk_nodes[i + 1]
        zk_nodes[2] >> zk_nodes[0]  # Loop back
        
        # Internal Kafka Replication
        for i, node in enumerate(broker_nodes[:-1]):
            node >> broker_nodes[i + 1]
        broker_nodes[2] >> broker_nodes[0]  # Loop back
        
        # Storage Attachment (Dynamic RAID)
        block_storage >> broker_nodes[0]
        block_storage >> broker_nodes[1]
        block_storage >> broker_nodes[2]
        
        # Service Dependencies (Data Flow)
        broker_nodes >> rest_proxy
        broker_nodes >> connect
        broker_nodes >> schema_reg
        broker_nodes >> ksql
        
        schema_reg >> broker_nodes  # Write schemas
        connect >> broker_nodes     # Write topics
        ksql >> broker_nodes        # Read/Write streams
        
        # Control Center Dependencies
        control_center >> broker_nodes
        control_center >> ksql
        control_center >> schema_reg

    # --- IaC & Automation Layer ---
    with Cluster("3. Infrastructure as Code & Bootstrap"):
        terraform = Terraform("Terraform Configs")
        cloud_init = Linux("cloud-init (user_data)")
        
        # Bootstrap Scripts
        install_script = Shell("install.sh")
        firewall_script = Shell("firewall.sh")
        disk_script = Shell("disks.sh")
        helper_script = Python("kafka_deploy_helper.sh")
        
        # Component Specific Scripts
        zk_script = Shell("zookeeper.sh")
        broker_script = Shell("broker.sh")
        connect_script = Shell("connect.sh")
        rest_script = Shell("rest.sh")
        schema_script = Shell("schema_registry.sh")
        ksql_script = Shell("ksql.sh")
        cc_script = Shell("control_center.sh")
        
        # Flow: Terraform creates VM -> cloud-init runs -> Scripts execute
        terraform >> cloud_init
        
        cloud_init >> install_script
        cloud_init >> firewall_script
        cloud_init >> disk_script
        
        # Helper generates configs
        helper_script >> broker_script
        helper_script >> connect_script
        helper_script >> zk_script
        helper_script >> rest_script
        helper_script >> schema_script
        helper_script >> ksql_script
        helper_script >> cc_script
        
        # Scripts configure specific VMs
        install_script >> broker_nodes
        firewall_script >> broker_nodes
        disk_script >> broker_nodes
        broker_script >> broker_nodes
        connect_script >> connect
        zk_script >> zk_nodes
        rest_script >> rest_proxy
        schema_script >> schema_reg
        ksql_script >> ksql
        cc_script >> control_center

    # --- External Integrations ---
    with Cluster("4. Oracle Ecosystem Integrations"):
        adw = Custom("Oracle ADW/ATP", css="fill:#007bff")
        oss = Custom("OCI Object Storage", css="fill:#007bff", margin_bottom="15px")
        
        jdbc_conn = Custom("JDBC Sink Connector", css="fill:#ddd")
        s3_conn = Custom("S3 Sink Connector", css="fill:#ddd")
        
        # Data Sinking
        broker_nodes >> jdbc_conn >> adw
        broker_nodes >> s3_conn >> oss
        
        # Public Exposure
        rest_proxy >> igw
        control_center >> igw
        
        # Security
        broker_nodes >> OAuth2("Confluent OAuth2")

    # --- Legend ---
    with Cluster("5. Legend", box_style=BoxStyle("rounded")):
        Custom("Community Edition", css="fill:#cce5ff")
        Custom("Enterprise Edition", css="fill:#f0f0f0")
        Custom("IaC & Automation", css="fill:#e2e3e5")
        Custom("Oracle Integrations", css="fill:#007bff")