from diagrams import Cluster, Cloud, Box, Shape, Node
from diagrams.aws.general import Internet
from diagrams.oci.network import VCN
from diagrams.oci.network import SecurityLists
from diagrams.oci.compute import VirtualMachine
from diagrams.oci.database import DBService
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import Cassandra
from diagrams.programming.language import Shell
from diagrams.programming.language import Terraform
from diagrams.aws.network import InternetGateway
from diagrams.onprem.vcs import Github
from diagrams.aware.general import Web
from diagrams.generic.network import Subnet
from diagrams.generic.network import SubnetPublic
from diagrams.generic.network import SubnetPrivate
from diagrams.generic.network import Router
from diagrams.oci.security import MaxSecurityZone
from diagrams.oci.storage import BlockStorage
from diagrams.onprem.monitoring import Prometheus
from diagrams.onprem.monitoring import Grafana
from diagrams.onprem.monitoring import Kibana
from diagrams.onprem.database import PostgreSQL

# Create Containers for logical grouping
terraform_container = Cluster("Terraform Provisioning Layer")
scripts_container = Cluster("Cloud-Init Runtime Configuration")
infrastructure_container = Cluster("OCI Infrastructure Layer")
application_container = Cluster("Confluent Application Layer")
monitoring_container = Cluster("Monitoring & Observability")

# Terraform Layer Components
terraform_module = Node("Terraform", shape="box", style="rounded", color="#82B1FF")
provider = Node("provider.tf", shape="box", size="SMALL")
variables = Node("variables.tf", shape="box", size="SMALL")
network_config = Node("network.tf", shape="box", size="SMALL")
brokers_tf = Node("brokers.tf", shape="box", size="SMALL")
connect_tf = Node("connect.tf", shape="box", size="SMALL")
schema_registry_tf = Node("schema_registry.tf", shape="box", size="SMALL")
control_center_tf = Node("control_center.tf", shape="box", size="SMALL")

# Cloud-Init Scripts
cloud_init = Node("Cloud-Init Scripts", shape="folder", color="#28A745")
disks_script = Node("disks.sh (RAID 0)", shape="box", size="SMALL")
config_script = Node("my-config.sh", shape="box", size="SMALL")

# Infrastructure Layer Components (OCI Specific)
oci_vcn = Node("VCN", shape="cloud", color="#E7E7E7")
internet_gateway = Node("IGW", shape="cloud", color="#E7E7E7")
security_list = Node("Security List", shape="box", style="dashed", color="#6c757d")
public_subnet = Node("Public Subnet", shape="box", style="rounded", color="#CCE5FF")
private_subnet = Node("Private Subnet", shape="box", style="rounded", color="#CCE5FF")
ad_domain = Node("Availability Domain (AD)", shape="box", size="SMALL", color="#f0f0f0")

# Application Components
kafka_brokers = Node("Kafka Brokers (3-node)", shape="box", style="filled", color="#0078D4")
zookeeper = Node("ZooKeeper (3-node)", shape="box", style="filled", color="#0078D4")
schema_registry = Node("Schema Registry", shape="box", style="filled", color="#0078D4")
kafka_connect = Node("Kafka Connect", shape="box", style="filled", color="#0078D4")
rest_proxy = Node("REST Proxy", shape="box", style="filled", color="#0078D4")
ksql = Node("KSQL Service", shape="box", style="filled", color="#0078D4")
control_center = Node("Control Center", shape="box", style="filled", color="#FFD700", size="SMALL")

# Storage
dynamic_volumes = Node("Dynamic Block Volumes (iSCSI)", shape="box", style="dotted", color="#666")

# Monitoring
prometheus_node = Node("Prometheus", shape="box", color="#F2994A")
grafana_node = Node("Grafana", shape="box", color="#FF9F1A")
kibana_node = Node("Kibana", shape="box", color="#FF5618")

# Drawings
# 1. Terraform Layer
terraform_container.add(terraform_module)
terraform_container.add(provider)
terraform_container.add(variables)
terraform_container.add(network_config)
terraform_container.add(brokers_tf)
terraform_container.add(connect_tf)
terraform_container.add(schema_registry_tf)
terraform_container.add(control_center_tf)

# 2. Cloud-Init Scripts
scripts_container.add(cloud_init)
scripts_container.add(disks_script)
scripts_container.add(config_script)

# 3. Infrastructure Layer
infrastructure_container.add(oci_vcn)
infrastructure_container.add(internet_gateway)
infrastructure_container.add(security_list)
infrastructure_container.add(public_subnet)
infrastructure_container.add(private_subnet)
infrastructure_container.add(ad_domain)

# 4. Application Layer
application_container.add(kafka_brokers)
application_container.add(zookeeper)
application_container.add(schema_registry)
application_container.add(kafka_connect)
application_container.add(rest_proxy)
application_container.add(ksql)
application_container.add(control_center)

# 5. Monitoring Layer
monitoring_container.add(prometheus_node)
monitoring_container.add(grafana_node)
monitoring_container.add(kibana_node)

# Connections & Relationships

# Terraform to Scripts
terraform_module -> cloud_init: "injects user_data"

# Scripts to Infrastructure
cloud_init -> disks_script: "orchestrates"
disks_script -> dynamic_volumes: "creates RAID 0"
cloud_init -> kafka_brokers: "configures services"
cloud_init -> zookeeper: "configures services"

# Infrastructure to Application (Network Topology)
public_subnet -> kafka_brokers: "advertised listeners (Public IP)"
private_subnet -> schema_registry: "internal communication"
private_subnet -> kafka_connect: "internal communication"
private_subnet -> ks sql: "internal communication"
private_subnet -> rest_proxy: "internal communication"

# Security List Applied to Infrastructure
security_list -> public_subnet: "enforces NSL"
security_list -> private_subnet: "enforces NSL"

# Application Interactions
kafka_brokers -> zookeeper: "coordination"
kafka_brokers -> schema_registry: "schema fetch"
kafka_connect -> schema_registry: "schema fetch"
kafka_connect -> kafka_brokers: "produce/consume"
rest_proxy -> kafka_brokers: "fetch data"
ksql -> kafka_brokers: "query streams"
control_center -> kafka_brokers: "monitoring"
control_center -> zookeeper: "monitoring"

# Application to Infrastructure (Storage)
kafka_brokers -> dynamic_volumes: "mounts /data"

# Monitoring Integration
prometheus_node -> kafka_brokers: "scrape metrics"
prometheus_node -> zookeeper: "scrape metrics"
grafana_node -> prometheus_node: "visualize"
kibana_node -> kafka_brokers: "logs"

# Final Output
diagram = (
    Box("Oracle Cloud Infrastructure Confluent Deployment", width=14, height=10)
    + terraform_container
    + scripts_container
    + infrastructure_container
    + application_container
    + monitoring_container
)

# Add external internet connection for public components
Internet -> kafka_brokers: "Client Access (Public)"
Internet -> rest_proxy: "Client Access (Public)"
Internet -> kafka_connect: "Client Access (Public)"

print(diagram.draw_dot())