from diagrams.cloud.aws import EC2, ECS, DynamoDB, RDS, Lambda, Route53, EBS
from diagrams.cloud.gcp import ComputeEngine, KubernetesEngine, CloudStorage, BigQuery, CloudFunctions, CloudDNS, BigTable
from diagrams.cloud.other import DigitalOcean, Vultr, AlibabaCloud, OpenStack
from diagrams.programming.language import Go
from diagrams.programming.pattern import Builder
from diagrams.programming.flowchart import Process
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import InputOutput

# Define the core abstraction layer
interface_layer = Process("gocloudinterface")
interface_layer.style = ("fill:#e0f7fa", "stroke:#006064")
interface_layer.add(
    "CommonInterface",
    "ExtendedInterface"
)

# Define the factory layer
factory_layer = Process("gocloud")
factory_layer.style = ("fill:#fff9c4", "stroke:#fbc02d")
factory_layer.add("CloudProvider")

# Define Provider Specific Implementations
provider_aws = EC2("AWS")
provider_aws.add("ECS")
provider_aws.add("DynamoDB")
provider_aws.add("RDS")
provider_aws.add("Lambda")
provider_aws.add("Route53")
provider_aws.add("EBS")

provider_gcp = ComputeEngine("Google Cloud")
provider_gcp.add("KubernetesEngine")
provider_gcp.add("CloudStorage")
provider_gcp.add("BigQuery")
provider_gcp.add("CloudFunctions")
provider_gcp.add("CloudDNS")
provider_gcp.add("BigTable")

provider_alibaba = AlibabaCloud("Alibaba Cloud")
provider_alibaba.add("ECS")
provider_alibaba.add("ContainerService")
provider_alibaba.add("ObjectStorageService")
provider_alibaba.add("RelationalDatabaseService")

provider_digitalocean = DigitalOcean("DigitalOcean")
provider_digitalocean.add("Droplet")
provider_digitalocean.add("Volume")

provider_vultr = Vultr("Vultr")
provider_vultr.add("BareMetal")
provider_vultr.add("BlockStorage")
provider_vultr.add("SQL")

provider_openstack = OpenStack("OpenStack")
provider_openstack.add("Nova")
provider_openstack.add("Glance")
provider_openstack.add("Cinder")

# Define Architectural Patterns
builder_pattern = Builder("Builder Pattern")
auth_layer = Process("Auth Layer")
abstraction_layer = Process("Abstraction")

# Connections and Arrows
# Core Factory to Providers
factory_layer >> provider_aws
factory_layer >> provider_gcp
factory_layer >> provider_alibaba
factory_layer >> provider_digitalocean
factory_layer >> provider_vultr
factory_layer >> provider_openstack

# Interface to Factory
interface_layer >> factory_layer

# Providers to Services (Internal Implementation)
provider_aws.add("EC2") >> provider_aws.add("ECS")
provider_aws.add("EC2") >> provider_aws.add("DynamoDB")
provider_gcp.add("ComputeEngine") >> provider_gcp.add("KubernetesEngine")
provider_gcp.add("ComputeEngine") >> provider_gcp.add("BigQuery")
provider_alibaba.add("ECS") >> provider_alibaba.add("ContainerService")
provider_alibaba.add("ECS") >> provider_alibaba.add("ObjectStorageService")

# Abstract Patterns connecting to major implementations
builder_pattern >> provider_aws
builder_pattern >> provider_alibaba
builder_pattern >> provider_vultr

abstraction_layer >> factory_layer
auth_layer >> provider_aws
auth_layer >> provider_gcp
auth_layer >> provider_alibaba
auth_layer >> provider_digitalocean
auth_layer >> provider_vultr
auth_layer >> provider_openstack

# Styling and Layout adjustments
graph_attr = {
    "rankdir": "BT",
    "fontname": "Arial",
    "fontsize": "14"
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
CloudDiagram += provider_aws
CloudDiagram += provider_gcp
CloudDiagram += provider_alibaba
CloudDiagram += provider_digitalocean
CloudDiagram += provider_vultr
CloudDiagram += provider_openstack
CloudDiagram += builder_pattern
CloudDiagram += auth_layer
CloudDiagram += abstraction_layer

# Add edges to the diagram
CloudDiagram += provider_aws.add("EC2") >> provider_aws.add("ECS")
CloudDiagram += provider_aws.add("EC2") >> provider_aws.add("DynamoDB")
CloudDiagram += provider_gcp.add("ComputeEngine") >> provider_gcp.add("KubernetesEngine")
CloudDiagram += provider_gcp.add("ComputeEngine") >> provider_gcp.add("BigQuery")
CloudDiagram += provider_alibaba.add("ECS") >> provider_alibaba.add("ContainerService")
CloudDiagram += provider_alibaba.add("ECS") >> provider_alibaba.add("ObjectStorageService")
CloudDiagram += provider_aws >> provider_gcp
CloudDiagram += provider_aws >> provider_alibaba
CloudDiagram += provider_aws >> provider_digitalocean
CloudDiagram += provider_aws >> provider_vultr
CloudDiagram += provider_aws >> provider_openstack
CloudDiagram += interface_layer >> factory_layer
CloudDiagram += factory_layer >> provider_aws
CloudDiagram += factory_layer >> provider_gcp
CloudDiagram += factory_layer >> provider_alibaba
CloudDiagram += factory_layer >> provider_digitalocean
CloudDiagram += factory_layer >> provider_vultr
CloudDiagram += factory_layer >> provider_openstack
CloudDiagram += builder_pattern >> provider_aws
CloudDiagram += builder_pattern >> provider_alibaba
CloudDiagram += builder_pattern >> provider_vultr
CloudDiagram += abstraction_layer >> factory_layer
CloudDiagram += auth_layer >> provider_aws
CloudDiagram += auth_layer >> provider_gcp
CloudDiagram += auth_layer >> provider_alibaba
CloudDiagram += auth_layer >> provider_digitalocean
CloudDiagram += auth_layer >> provider_vultr
CloudDiagram += auth_layer >> provider_openstack

CloudDiagram.draw("diagrams/leopardslab_gocloud_architecture.svg")