from diagrams.cloud.generic import Cloud
from diagrams.cloud.msa import AzureCloud
from diagrams.cloud.aws import AWS
from diagrams.cloud.gcp import GCP
from diagrams.cloud.other import OpenStack
from diagrams.cloud.other import DigitalOcean
from diagrams.cloud.other import Vultr
from diagrams.cloud.other import AlibabaCloud
from diagrams.programming.language import Go
from diagrams.programming.framework import Builder
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision

# Define the main architecture layers
# 1. Core Interface Layer
interface_layer = Process("gocloudinterface")
interface_layer.style = ("fill:#e0f7fa", "stroke:#006064")
interface_layer.add(
    "CommonInterface",
    "ExtendedInterface"
)

# 2. Factory Layer
factory_layer = Process("gocloud")
factory_layer.style = ("fill:#fff9c4", "stroke:#fbc02d")
factory_layer.add("CloudProvider")

# 3. Provider Implementation Layers
provider_aws = Cloud("AWS")
provider_gcp = Cloud("GCP")
provider_alibaba = Cloud("AlibabaCloud")
provider_digitalocean = Cloud("DigitalOcean")
provider_vultr = Cloud("Vultr")
provider_openstack = OpenStack("OpenStack")

# 4. Service Components per Provider
# AWS
aws_compute = Cloud("EC2")
aws_container = Cloud("ECS")
aws_storage = Cloud("EBS")
aws_db = Cloud("DynamoDB")
aws_network = Cloud("Route53")

# GCP
gcp_compute = Cloud("GCE")
gcp_container = Cloud("GKE")
gcp_storage = Cloud("BigTable")
gcp_db = Cloud("BigQuery")
gcp_network = Cloud("GCP")

# Alibaba
ali_compute = Cloud("ECS")
ali_container = Cloud("ContainerService")
ali_storage = Cloud("ObjectStorageService")
ali_db = Cloud("RelationalDatabaseService")
ali_network = Cloud("EIP")

# Vultr
vultr_compute = Cloud("BareMetal")
vultr_storage = Cloud("BlockStorage")
vultr_db = Cloud("SQL")

# DigitalOcean
do_compute = Cloud("Droplet")
do_storage = Cloud("Volume")

# 5. Architectural Patterns (Abstract Nodes)
builder_pattern = Builder("Builder Pattern")
auth_layer = Process("Auth Layer")
abstraction_layer = Process("Abstraction")

# Connections and Arrows
# Core Factory to Providers
factory_layer >> aws_compute
factory_layer >> gcp_compute
factory_layer >> ali_compute
factory_layer >> vultr_compute
factory_layer >> do_compute
factory_layer >> provider_openstack

# Interface to Factory
interface_layer >> factory_layer

# Providers to Services (Internal Implementation)
aws_compute >> aws_storage
gcp_compute >> gcp_storage
ali_compute >> ali_storage
vultr_compute >> vultr_storage
do_compute >> do_storage

# Abstract Patterns connecting to major implementations
builder_pattern >> aws_compute
builder_pattern >> ali_compute
builder_pattern >> vultr_compute

abstraction_layer >> factory_layer
auth_layer >> aws_compute
auth_layer >> gcp_compute
auth_layer >> ali_compute
auth_layer >> vultr_compute
auth_layer >> do_compute
auth_layer >> provider_openstack

# Styling and Layout adjustments
graph_attr = {
    "rankdir": "BT",
    "fontname": "Arial",
    " fontsize": "14"
}

# Draw the diagram
CloudDiagram = Cloud(
    "leopardslab_gocloud",
    graph_attr=graph_attr,
    node_attr={
        "shape": "box",
        "style": "filled",
        "fillcolor": "#ffffff",
        "fontcolor": "#333333",
        "penwidth": "2"
    },
    edge_attr={
        "color": "#666666",
        "fontcolor": "#333333",
        "fontsize": "10"
    }
)

# Add nodes to the diagram
CloudDiagram += interface_layer
CloudDiagram += factory_layer
CloudDiagram += aws_compute
CloudDiagram += gcp_compute
CloudDiagram += ali_compute
CloudDiagram += vultr_compute
CloudDiagram += do_compute
CloudDiagram += provider_openstack
CloudDiagram += builder_pattern
CloudDiagram += auth_layer
CloudDiagram += abstraction_layer

# Add edges to the diagram
CloudDiagram += aws_compute >> aws_storage
CloudDiagram += gcp_compute >> gcp_storage
CloudDiagram += ali_compute >> ali_storage
CloudDiagram += vultr_compute >> vultr_storage
CloudDiagram += do_compute >> do_storage
CloudDiagram += interface_layer >> factory_layer
CloudDiagram += factory_layer >> aws_compute
CloudDiagram += factory_layer >> gcp_compute
CloudDiagram += factory_layer >> ali_compute
CloudDiagram += factory_layer >> vultr_compute
CloudDiagram += factory_layer >> do_compute
CloudDiagram += factory_layer >> provider_openstack
CloudDiagram += builder_pattern >> aws_compute
CloudDiagram += builder_pattern >> ali_compute
CloudDiagram += builder_pattern >> vultr_compute
CloudDiagram += abstraction_layer >> factory_layer
CloudDiagram += auth_layer >> aws_compute
CloudDiagram += auth_layer >> gcp_compute
CloudDiagram += auth_layer >> ali_compute
CloudDiagram += auth_layer >> vultr_compute
CloudDiagram += auth_layer >> do_compute
CloudDiagram += auth_layer >> provider_openstack

CloudDiagram.draw("diagrams/leopardslab_gocloud_architecture.svg")