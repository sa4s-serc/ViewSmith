from diagrams import Diagram, Cluster, Entity
from diagrams.aws.network import VPC, InternetGateway, Subnet
from diagrams.aws.compute import EC2
from diagrams.onprem.database import Zookeeper
from diagrams.onprem.messaging import Kafka
from diagrams.onprem.web import REST
from diagrams.onprem.iac import Terraform
from diagrams.onprem.iac import Ansible
from diagrams.oci.storage import BlockStorage
from diagrams.oci.network import SecurityList
from diagrams.programming.language import Shell
from diagrams.generic.os import Linux
from diagrams.programming.framework import Python
from diagrams.onprem.auth import OAuth2
from diagrams.onprem.aws import Database

with Diagram("Oracle OCI Confluent Platform Architecture", show=False, direction="TB"):
    
    # Infrastructure Layer
    with Cluster("Oracle Cloud Infrastructure (OCI)"):
        vcn = VPC("Virtual Cloud Network (VCN)")
        igw = InternetGateway("Internet Gateway")
        subnet = Subnet("Compute Subnet")
        sec_list = SecurityList("Security Lists")
        block_storage = BlockStorage("Block Volumes (RAID-0)")
        
        # Internet Gateway Connection
        igw >> vcn
        vcn >> subnet
        subnet >> sec_list
        
        # Compute Layer
        with Cluster("Compute Cluster (VM.Standard)"):
            # Zookeeper Cluster
            zk_nodes = [EC2(f"Zookeeper Node {i}") for i in range(1, 4)]
            
            # Kafka Brokers
            broker_nodes = [EC2(f"Kafka Broker {i}") for i in range(1, 4)]
            
            # Services
            rest_proxy = EC2("Kafka REST Proxy")
            connect = EC2("Confluent Connect")
            schema_reg = EC2("Schema Registry")
            ksql = EC2("KSQL Server")
            
            # Enterprise Only
            control_center = EC2("Control Center", cond="Enterprise Only")
            
            # Internal Zookeeper Consensus
            zk_nodes[0] >> zk_nodes[1] >> zk_nodes[2]
            
            # Internal Kafka Replication
            broker_nodes[0] >> broker_nodes[1] >> broker_nodes[2]
            
            # Storage Attachment
            block_storage >> broker_nodes
            
            # Service Dependencies
            broker_nodes >> rest_proxy
            broker_nodes >> connect
            broker_nodes >> schema_reg
            broker_nodes >> ksql
            
            # Schema Registry Write
            schema_reg >> broker_nodes
            
            # Connect Write
            connect >> broker_nodes
            
            # KSQL Read/Write
            ksql >> broker_nodes
            
            # Control Center Dependencies
            control_center >> broker_nodes
            control_center >> ksql
            control_center >> schema_reg
    
    # IaC & Automation Layer
    with Cluster("Infrastructure as Code & Bootstrap"):
        terraform = Terraform("Terraform Configs")
        cloud_init = Shell("cloud-init (user_data)")
        install_script = Shell("install.sh")
        firewall_script = Shell("firewall.sh")
        disk_script = Shell("disks.sh")
        broker_script = Shell("broker.sh")
        connect_script = Shell("connect.sh")
        zk_script = Shell("zookeeper.sh")
        rest_script = Shell("rest.sh")
        schema_script = Shell("schema_registry.sh")
        ksql_script = Shell("ksql.sh")
        cc_script = Shell("control_center.sh")
        helper_script = Python("kafka_deploy_helper.sh")
        
        # Bootstrap Flow
        cloud_init >> install_script
        cloud_init >> firewall_script
        cloud_init >> disk_script
        
        # Configuration Generation
        helper_script >> broker_script
        helper_script >> connect_script
        helper_script >> zk_script
        helper_script >> rest_script
        helper_script >> schema_script
        helper_script >> ksql_script
        helper_script >> cc_script
        
        # Script Execution on Nodes
        terraform >> cloud_init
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
    
    # External Integrations
    with Cluster("Oracle Ecosystem Integrations"):
        adw = Database("Oracle ADW/ATP")
        oss = BlockStorage("OCI Object Storage")
        jdbc_connector = Entity("JDBC Sink Connector")
        s3_connector = Entity("S3 Sink Connector")
        
        # Data Flow
        broker_nodes >> jdbc_connector >> adw
        broker_nodes >> s3_connector >> oss
        
        # Public Access
        rest_proxy >> igw
        control_center >> igw
        
        # Authentication
        broker_nodes >> OAuth2("Confluent OAuth2")

    # Legend
    with Cluster("Legend"):
        Entity("Community Edition Components")
        Entity("Enterprise Edition Components")
        Entity("IaC & Automation")
        Entity("Oracle Integrations")