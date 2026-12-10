from diagrams import Diagram, Cluster
from diagrams.aws.compute import EC2, EC2Instance
from diagrams.aws.network import VPC, InternetGateway, Subnet
from diagrams.onprem.database import Zookeeper
from diagrams.onprem.messaging import Kafka
from diagrams.onprem.web import REST, Nginx
from diagrams.oci.storage import BlockStorage
from diagrams.programming.language import Shell, Bash
from diagrams.programming.framework import Python
from diagrams.generic.os import Linux

with Diagram("Oracle OCI Confluent Platform Architecture", show=False):
    with Cluster("Oracle Cloud Infrastructure (OCI)"):
        vcn = VPC("VCN")
        igw = InternetGateway("Internet Gateway")
        subnet = Subnet("Compute Subnet")
        block_storage = BlockStorage("Block Volume (RAID-0)")
        
        # Internet Access
        igw >> vcn
        
        # Compute Layer
        with Cluster("Compute Cluster (VM.Standard)"):
            zk = EC2("Zookeeper Node 1")
            zk2 = EC2("Zookeeper Node 2")
            zk3 = EC2("Zookeeper Node 3")
            
            broker = [EC2(f"Kafka Broker {i}") for i in range(1, 4)]
            
            # Connectors and Services
            rest = EC2("Kafka REST Proxy")
            connect = EC2("Confluent Connect")
            schema_reg = EC2("Schema Registry")
            ksql = EC2("KSQL Server")
            
            # Enterprise Only
            cc = EC2("Control Center", cond="Enterprise Only")
            
            # Storage Layer
            block_storage >> broker
        
        # Bootstrap & Automation Layer
        with Cluster("Bootstrap & Automation"):
            user_data = Shell("user_data (cloud-init)")
            install = Bash("install.sh")
            firewall = Bash("firewall.sh")
            disks = Bash("disks.sh")
            broker_config = Bash("broker.sh")
            connect_config = Bash("connect.sh")
            zk_config = Bash("zookeeper.sh")
            rest_config = Bash("rest.sh")
            schema_config = Bash("schema_registry.sh")
            ksql_config = Bash("ksql.sh")
            cc_config = Bash("control_center.sh")
            
            python_script = Python("kafka_deploy_helper.sh")
        
        # External Integrations
        with Cluster("Oracle Integrations"):
            adw = EC2("Oracle ADW/ATP")
            oss = EC2("OCI Object Storage")
            jdbc_sink = Bash("JDBC Sink Connector")
            s3_sink = Bash("S3 Sink Connector")

    # Networking & Security
    subnet << vcn
    vcn >> rest
    vcn >> connect
    vcn >> schema_reg
    vcn >> ksql
    subnet >> cc
    
    # Bootstrap Flow
    user_data >> install
    user_data >> firewall
    user_data >> disks
    user_data >> broker_config
    user_data >> connect_config
    user_data >> zk_config
    user_data >> rest_config
    user_data >> schema_config
    user_data >> ksql_config
    user_data >> cc_config
    
    # Configuration Logic
    python_script >> broker_config
    python_script >> connect_config
    python_script >> zk_config
    python_script >> rest_config
    python_script >> schema_config
    python_script >> ksql_config
    python_script >> cc_config
    
    # Component Interactions (Internal Cluster)
    zk >> zk2 >> zk3
    zk >> broker
    broker[0] >> broker[1] >> broker[2]
    broker >> rest
    broker >> connect
    broker >> schema_reg
    broker >> ksql
    schema_reg >> broker
    connect >> broker
    ksql >> broker
    
    # Enterprise Dependencies
    cc >> broker
    cc >> ksql
    cc >> schema_reg
    
    # External Data Flow
    rest >> igw
    cc >> igw
   jdbc_sink << broker
   jdbc_sink >> adw
    s3_sink << broker
    s3_sink >> oss