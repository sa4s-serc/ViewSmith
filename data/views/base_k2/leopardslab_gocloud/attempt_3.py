from graphviz import Digraph
from graphviz import Graph

graph = Digraph(
    name="leopardslab_gocloud_architecture",
    description="gocloud: Go library abstracting 11+ cloud providers behind a unified interface",
    graph_attr={"rankdir": "LR", "bgcolor": "white", "fontname": "Helvetica"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
    edge_attr={"fontname": "Helvetica", "fontsize": "9"},
)

fa = graph.node("facade", "gocloud package\nCore Facade\nGocloud interface\n19 module methods", shape="box", style="rounded,filled", fillcolor="#E8F4FD", fontcolor="#1F4E79")
cv = graph.node("cloudprovider", "CloudProvider(provider)\nFactory function", shape="box", style="rounded,filled", fillcolor="#E8F4FD", fontcolor="#1F4E79")
provider = graph.node("providers", "Provider packages\naws | ali | google | vultr | digitalocean | rackspace | openstack", shape="box", style="rounded,filled", fillcolor="#FFF2CC", fontcolor="#7F6000")

graph.edge("facade", "providers", "embeds", color="#1F4E79", label="service clients")
graph.edge("cloudprovider", "providers", "instantiates", color="#1F4E79", label="factory", style="dashed")

graph.edge("providers", "providers", "exposes", style="dotted", color="#B45309", label="getters (Compute(), Storage(), ...)")

aws = graph.node("aws", "AWS Provider\nEC2 ECS GCE S3 EBS Route53 Lambda DynamoDB Redshift SNS Kinesis\nSigV4/SigV2 auth")
ali = graph.node("ali", "Ali Provider\nECS Ali SLB Ali OSS Ali DNS\naliauth signing")
google = graph.node("google", "Google Provider\nGCE GKE GCS BigQuery Pub/Sub Dataflow\nJWT auth")
vultr = graph.node("vultr", "Vultr Provider\nDroplets Storage DNS\ntoken auth")
do = graph.node("do", "DigitalOcean\nDroplets Spaces DNS\ntoken auth")

graph.edge("providers", "aws", style="solid", color="#1F6FEB")
graph.edge("providers", "ali", style="solid", color="#1F6FEB")
graph.edge("providers", "google", style="solid", color="#1F6FEB")
graph.edge("providers", "vultr", style="solid", color="#1F6FEB")
graph.edge("providers", "do", style="solid", color="#1F6FEB")
graph.edge("vultr", "rackspace", style="dotted", color="#B45309", label="stub")
graph.edge("do", "openstack", style="dotted", color="#B45309", label="stub")

rackspace = graph.node("rackspace", "Rackspace\nstub/placeholder", fillcolor="#F8CECC", fontcolor="#842029")
openstack = graph.node("openstack", "OpenStack Nova\nWIP no-op lifecycle", fillcolor="#F8CECC", fontcolor="#842029")

# Module service categories
compute = graph.node("compute", "Compute\nEC2 ECS GCE Ali ECS Droplets Vultr\n(stubs: Rackspace, Nova WIP)", fillcolor="#D9EAD3", fontcolor="#274E13")
container = graph.node("container", "Container\nAWS ECS, Google GKE", fillcolor="#D9EAD3", fontcolor="#274E13")
storage = graph.node("storage", "Storage\nAWS S3/EBS, Ali OSS, GCS, DO Spaces\n(stubs: Azure, Cinder)", fillcolor="#D9EAD3", fontcolor="#274E13")
dns = graph.node("dns", "DNS\nRoute53, Ali, Google, DO, Vultr\n(stubs: Azure, Rackspace, Designate)", fillcolor="#D9EAD3", fontcolor="#274E13")
lb = graph.node("lb", "Load Balancer\nAWS ALB, Ali SLB, Google LB, DO LB\n(stubs: Azure, Neutron, Rackspace)", fillcolor="#D9EAD3", fontcolor="#274E13")
db = graph.node("database", "Database\nDynamoDB, BigQuery, Bigtable\n(stubs: Ali, Azure, DO)", fillcolor="#D9EAD3", fontcolor="#274E13")
serverless = graph.node("serverless", "Serverless\nAWS Lambda, Google Cloud Functions\n(stubs: Ali, Azure, DO)", fillcolor="#D9EAD3", fontcolor="#274E13")
analytics = graph.node("analytics", "Analytics/ML/Notifications/Stream\nAWS: Redshift, ML, SNS, Kinesis\nGoogle: BigQuery, ML, Pub/Sub, Dataflow", fillcolor="#D9EAD3", fontcolor="#274E13")

# Facade to services
graph.edge("facade", "compute", color="#2E7D32", label="Compute()")
graph.edge("facade", "container", color="#2E7D32", label="Container()")
graph.edge("facade", "storage", color="#2E7D32", label="Storage()")
graph.edge("facade", "dns", color="#2E7D32", label="DNS()")
graph.edge("facade", "lb", color="#2E7D32", label="LoadBalancer()")
graph.edge("facade", "db", color="#2E7D32", label="Database()")
graph.edge("facade", "serverless", color="#2E7D32", label="Serverless()")
graph.edge("facade", "analytics", color="#2E7D32", label="Analytics()")

# Provider to service mapping
graph.edge("aws", "compute", style="dotted", color="#1F6FEB", label="EC2/ECS")
graph.edge("google", "compute", style="dotted", color="#1F6FEB", label="GCE")
graph.edge("vultr", "compute", style="dotted", color="#1F6FEB", label="Droplets")
graph.edge("do", "compute", style="dotted", color="#1F6FEB", label="Droplets")
graph.edge("ali", "compute", style="dotted", color="#1F6FEB", label="Ali ECS")
graph.edge("aws", "container", style="dotted", color="#1F6FEB", label="ECS")
graph.edge("google", "container", style="dotted", color="#1F6FEB", label="GKE")
graph.edge("aws", "storage", style="dotted", color="#1F6FEB", label="S3/EBS")
graph.edge("ali", "storage", style="dotted", color="#1F6FEB", label="OSS")
graph.edge("google", "storage", style="dotted", color="#1F6FEB", label="GCS")
graph.edge("do", "storage", style="dotted", color="#1F6FEB", label="Spaces")
graph.edge("aws", "dns", style="dotted", color="#1F6FEB", label="Route53")
graph.edge("ali", "dns", style="dotted", color="#1F6FEB", label="Ali DNS")
graph.edge("google", "dns", style="dotted", color="#1F6FEB", label="Google DNS")
graph.edge("vultr", "dns", style="dotted", color="#1F6FEB", label="Vultr DNS")
graph.edge("do", "dns", style="dotted", color="#1F6FEB", label="DO DNS")
graph.edge("aws", "lb", style="dotted", color="#1F6FEB", label="ALB")
graph.edge("ali", "lb", style="dotted", color="#1F6FEB", label="SLB")
graph.edge("google", "lb", style="dotted", color="#1F6FEB", label="Google LB")
graph.edge("do", "lb", style="dotted", color="#1F6FEB", label="DO LB")
graph.edge("aws", "db", style="dotted", color="#1F6FEB", label="DynamoDB")
graph.edge("google", "db", style="dotted", color="#1F6FEB", label="BigQuery/Bigtable")
graph.edge("aws", "serverless", style="dotted", color="#1F6FEB", label="Lambda")
graph.edge("google", "serverless", style="dotted", color="#1F6FEB", label="Cloud Functions")
graph.edge("aws", "analytics", style="dotted", color="#1F6FEB", label="Redshift/SNS/Kinesis")
graph.edge("google", "analytics", style="dotted", color="#1F6FEB", label="BigQuery/PubSub/Dataflow")

# Request/Response patterns annotation
graph.edge("facade", "providers", style="dotted", color="#6B7280", label="Request:\nmap[string]interface{}", constraint="false")

# Response contract annotation
graph.node("resp", "Response Contract\ninterface{} map: status(int) + body(string)\nParseListDnsResp helpers", fillcolor="#EDEDED", fontcolor="#374151", shape="note")
graph.edge("providers", "resp", style="dotted", color="#6B7280", label="returns", constraint="false")
graph.edge("resp", "facade", style="dotted", color="#6B7280", label="parsed by", constraint="false")

# Builder pattern annotation
graph.node("builder", "Builder Pattern\nNewCreateDiskBuilder().DCID(...).Build()\nvalidates StrMissRequired fields", fillcolor="#EDEDED", fontcolor="#374151", shape="note")
graph.edge("builder", "providers", style="dotted", color="#6B7280", label="builds request maps", constraint="false")

graph.render(filename="leopardslab_gocloud_architecture", format="png", cleanup=False)
print("Diagram rendered: leopardslab_gocloud_architecture.png")