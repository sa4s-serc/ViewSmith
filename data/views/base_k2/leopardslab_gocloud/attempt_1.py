```python
from graphviz import Digraph

dot = Digraph(
    name="gocloud-architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white", "fontname": "Helvetica", "fontsize": "12"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica", "fontsize": "10"},
    edge_attr={"fontname": "Helvetica", "fontsize": "9"},
)

# Central facade layer (dark navy)
facade = dot.node(
    "facade",
    "gocloud Core\nUnified Gocloud Interface",
    fillcolor="#1f3864",
    fontcolor="white",
    shape="box",
    style="rounded,filled",
)

# Provider factory
factory = dot.node(
    "factory",
    "CloudProvider(provider)\nFactory",
    fillcolor="#2e75b6",
    shape="box",
    style="rounded,filled",
)

# Service category groups (subgraph clusters)
compute = dot.node(
    "compute",
    "Compute Services",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

container = dot.node(
    "container",
    "Container Orchestration",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

storage = dot.node(
    "storage",
    "Storage",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

dns = dot.node(
    "dns",
    "DNS",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

lb = dot.node(
    "lb",
    "Load Balancer",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

database = dot.node(
    "database",
    "Database",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

serverless = dot.node(
    "serverless",
    "Serverless",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

analytics = dot.node(
    "analytics",
    "Analytics / ML / Notifications / Streams",
    fillcolor="#e7e6e6",
    shape="box",
    style="rounded,filled",
)

# Fully implemented provider services (solid blue = implemented, dashed gray = stub)
aws_ec2 = dot.node("aws_ec2", "AWS EC2", fillcolor="#9dc3e6")
ali_ecs = dot.node("ali_ecs", "Ali ECS", fillcolor="#9dc3e6")
gce = dot.node("gce", "GCE", fillcolor="#9dc3e6")
vultr = dot.node("vultr", "Vultr", fillcolor="#9dc3e6")
do_droplets = dot.node("do_droplets", "DO Droplets", fillcolor="#9dc3e6")
rackspace = dot.node("rackspace", "Rackspace (stub)", fillcolor="#d9d9d9", style="dashed")
nova = dot.node("nova", "OpenStack Nova (WIP)", fillcolor="#d9d9d9", style="dashed")

aws_ecs = dot.node("aws_ecs", "AWS ECS", fillcolor="#9dc3e6")
gke = dot.node("gke", "GKE", fillcolor="#9dc3e6")
ali_containers = dot.node("ali_containers", "Ali Container", fillcolor="#9dc3e6")
azure_containers = dot.node("azure_containers", "Azure (stub)", fillcolor="#d9d9d9", style="dashed")
do_containers = dot.node("do_containers", "DO (stub)", fillcolor="#d9d9d9", style="dashed")
rackspace_containers = dot.node("rackspace_containers", "Rackspace (stub)", fillcolor="#d9d9d9", style="dashed")
vultr_containers = dot.node("vultr_containers", "Vultr (stub)", fillcolor="#d9d9d9", style="dashed")

aws_ebs = dot.node("aws_ebs", "AWS EBS", fillcolor="#9dc3e6")
ali_storage = dot.node("ali_storage", "Ali Storage", fillcolor="#9dc3e6")
gce_storage = dot.node("gce_storage", "GCE Storage", fillcolor="#9dc3e6")
s3 = dot.node("s3", "AWS S3", fillcolor="#9dc3e6")
do_storage = dot.node("do_storage", "DO Storage", fillcolor="#9dc3e6")
vultr_storage = dot.node("vultr_storage", "Vultr Storage", fillcolor="#9dc3e6")
azure_storage = dot.node("azure_storage", "Azure (stub)", fillcolor="#d9d9d9", style="dashed")
cinder = dot.node("cinder", "Cinder (stub)", fillcolor="#d9d9d9", style="dashed")

route53 = dot.node("route53", "AWS Route53", fillcolor="#9dc3e6")
ali_dns = dot.node("ali_dns", "Ali DNS", fillcolor="#9dc3e6")
gcp_dns = dot.node("gcp_dns", "Google DNS", fillcolor="#9dc3e6")
do_dns = dot.node("do_dns", "DO DNS", fillcolor="#9dc3e6")
vultr_dns = dot.node("vultr_dns", "Vultr DNS", fillcolor="#9dc3e6")
azure_dns = dot.node("azure_dns", "Azure (stub)", fillcolor="#d9d9d9", style="dashed")
rackspace_dns = dot.node("rackspace_dns", "Rackspace (stub)", fillcolor="#d9d9d9", style="dashed")
designate = dot.node("designate", "Designate (stub)", fillcolor="#d9d9d9", style="dashed")

aws_lb = dot.node("aws_lb", "AWS LB", fillcolor="#9dc3e6")
ali_lb = dot.node("ali_lb", "Ali LB", fillcolor="#9dc3e6")
gcp_lb = dot.node("gcp_lb", "Google LB", fillcolor="#9dc3e6")
do_lb = dot.node("do_lb", "DO LB", fillcolor="#9dc3e6")
azure_lb = dot.node("azure_lb", "Azure (stub)", fillcolor="#d9d9d9", style="dashed")
neutron = dot.node("neutron", "Neutron (stub)", fillcolor="#d9d9d9", style="dashed")
rackspace_lb = dot.node("rackspace_lb", "Rackspace (stub)", fillcolor="#d9d9d9", style="dashed")

dynamodb = dot.node("dynamodb", "AWS DynamoDB", fillcolor="#9dc3e6")
bigquery = dot.node("bigquery", "Google BigQuery", fillcolor="#9dc3e6")
bigtable = dot.node("bigtable", "Google Bigtable", fillcolor="#9dc3e6")
ali_db = dot.node("ali_db", "Ali DB (stub)", fillcolor="#d9d9d9", style="dashed")
azure_db = dot.node("azure_db", "Azure DB (stub)", fillcolor="#d9d9d9", style="dashed")
do_db = dot.node("do_db", "DO DB (stub)", fillcolor="#d9d9d9", style="dashed")

lambda_ = dot.node("lambda", "AWS Lambda", fillcolor="#9dc3e6")
gcf = dot.node("gcf", "Google Cloud Functions", fillcolor="#9dc3e6")
ali_serverless = dot.node("ali_serverless", "Ali (stub)", fillcolor="#d9d9d9", style="dashed")
azure_serverless = dot.node("azure_serverless", "Azure (stub)", fillcolor="#d9d9d9", style="dashed")
do_serverless = dot.node("do_serverless", "DO (stub)", fillcolor="#d9d9d9", style="dashed")

aws_redshift = dot.node("redshift", "AWS Redshift", fillcolor="#9dc3e6")
aws_ml = dot.node("aws_ml", "AWS ML", fillcolor="#9dc3e6")
aws_sns = dot.node("sns", "AWS SNS", fillcolor="#9dc3e6")
aws_kinesis = dot.node("kinesis", "AWS Kinesis", fillcolor="#9dc3e6")
gcp_pubsub = dot.node("pubsub", "Google Pub/Sub", fillcolor="#9dc3e6")
gcp_dataflow = dot.node("dataflow", "Google Dataflow", fillcolor="#9dc3e6")
most_stub = dot.node("most_stub", "Most others (stub)", fillcolor="#d9d9d9", style="dashed")

# Internal patterns (gray)
builder = dot.node(
    "builder",
    "Builder Pattern\nNewCreateDiskBuilder().DCID(...).Build()",
    fillcolor="#f2f2f2",
    shape="box",
    style="rounded",
)

typeswitch = dot.node(
    "typeswitch",
    "Type-Switch Request Parsing\nfor key, value := range param",
    fillcolor="#f2f2f2",
    shape="box",
    style="rounded",
)

# Authentication nodes
ali_auth = dot.node("ali_auth", "Ali Auth\n(aliauth signing)", fillcolor="#fff2cc")
aws_auth = dot.node("aws_auth", "AWS Auth\n(SigV2/SigV4)", fillcolor="#fff2cc")
google_auth = dot.node("google_auth", "Google Auth\n(JWT)", fillcolor="#fff2cc")
do_auth = dot.node("do_auth", "DO Auth\n(token header)", fillcolor="#fff2cc")
vultr_auth = dot.node("vultr_auth", "Vultr Auth\n(token header)", fillcolor="#fff2cc")
rackspace_auth = dot.node("rackspace_auth", "Rackspace Auth", fillcolor="#d9d9d9", style="dashed")

# Credential provider nodes
cred_aws = dot.node("cred_aws", "AWS Credentials", fillcolor="#d9e1f2")
cred_ali = dot.node("cred_ali", "Ali Credentials", fillcolor="#d9e1f2")
cred_google = dot.node("cred_google", "Google Credentials", fillcolor="#d9e1f2")
cred_do = dot.node("cred_do", "DO Credentials", fillcolor="#d9e1f2")
cred_vultr = dot.node("cred_vultr", "Vultr Credentials", fillcolor="#d9e1f2")
cred_rackspace = dot.node("cred_rackspace", "Rackspace Credentials", fillcolor="#d9d9d9", style="dashed")

# Response contract
resp = dot.node(
    "response",
    "Response Contract\ninterface{} map with status/body\nParseListDnsResp helpers",
    fillcolor="#e2efda",
    shape="box",
    style="rounded",
)

# Connect facade to factory
dot.edge(facade, factory, label="instantiates", color="#2e75b6")

# Connect factory to service categories
dot.edge(factory, compute, label="Compute")
dot.edge(factory, container, label="Container")
dot.edge(factory, storage, label="Storage")
dot.edge(factory, dns, label="DNS")
dot.edge(factory, lb, label="LoadBalancer")
dot.edge(factory, database, label="Database")
dot.edge(factory, serverless, label="Serverless")
dot.edge(factory, analytics, label="Analytics/ML/Notifications/Stream")

# Category -> provider services
dot.edge(compute, aws_ec2, label="aws", color="#2e75b6")
dot.edge(compute, ali_ecs, label="ali", color="#2e75b6")
dot.edge(compute, gce, label="google", color="#2e75b6")
dot.edge(compute, vultr, label="vultr", color="#2e75b6")
dot.edge(compute, do_droplets, label="digitalocean", color="#2e75b6")
dot.edge(compute, rackspace, color="#a6a6a6", style="dashed", label="rackspace")
dot.edge(compute, nova, color="#a6a6a6", style="dashed", label="openstack")

dot.edge(container, aws_ecs, label="aws", color="#2e75b6")
dot.edge(container, gke, label="google", color="#2e75b6")
dot.edge(container, ali_containers, label="ali", color="#2e75b6")
dot.edge(container, azure_containers, color="#a6a6a6", style="dashed", label="azure")
dot.edge(container, do_containers, color="#a6a6a6", style="dashed", label="do")
dot.edge(container, rackspace_containers, color="#a6a6a6", style="dashed", label="rackspace")
dot.edge(container, vultr_containers, color="#a6a6a6", style="dashed", label="vultr")

dot.edge(storage, aws_ebs, label="aws", color="#2e75b6")
dot.edge(storage, ali_storage, label="ali", color="#2e75b6")
dot.edge(storage, gce_storage, label="google", color="#2e75b6")
dot.edge(storage, s3, label="aws", color="#2e75b6")
dot.edge(storage, do_storage, label="do", color="#2e75b6")
dot.edge(storage, vultr_storage, label="vultr", color="#2e75b6")
dot.edge(storage, azure_storage, color="#a6a6a6", style="dashed", label="azure")
dot.edge(storage, cinder, color="#a6a6a6", style="dashed", label="cinder")

dot.edge(dns, route53, label="aws", color="#2e75b6")
dot.edge(dns, ali_dns, label="ali", color="#2e75b6")
dot.edge(dns, gcp_dns, label="google", color="#2e75b6")
dot.edge(dns, do_dns, label="do", color="#2e75b6")
dot.edge(dns, vultr_dns, label="vultr", color="#2e75b6")
dot.edge(dns, azure_dns, color="#a6a6a6", style="dashed", label="azure")
dot.edge(dns, rackspace_dns, color="#a6a6a6", style="dashed", label="rackspace")
dot.edge(dns, designate, color="#a6a6a6", style="dashed", label="designate")

dot.edge(lb, aws_lb, label="aws", color="#2e75b6")
dot.edge(lb, ali_lb, label="ali", color="#2e75b6")
dot.edge(lb, gcp_lb, label="google", color="#2e75b6")
dot.edge(lb, do_lb, label="do", color="#2e75b6")
dot.edge(lb, azure_lb, color="#a6a6a6", style="dashed", label="azure")
dot.edge(lb, neutron, color="#a6a6a6", style="dashed", label="neutron")
dot.edge(lb, rackspace_lb, color="#a6a6a6", style="dashed", label="rackspace")

dot.edge(database, dynamodb, label="aws", color="#2e75b6")
dot.edge(database, bigquery, label="google", color="#2e75b6")
dot.edge(database, bigtable, label="google", color="#2e75b6")
dot.edge(database, ali_db, color="#a6a6a6", style="dashed", label="ali")
dot.edge(database, azure_db, color="#a6a6a6", style="dashed", label="azure")
dot.edge(database, do_db, color="#a6a6a6", style="dashed", label="do")

dot.edge(serverless, lambda_, label="aws", color="#2e75b6")
dot.edge(serverless, gcf, label="google", color="#2e75b6")
dot.edge(serverless, ali_serverless, color="#a6a6a6", style="dashed", label="ali")
dot.edge(serverless, azure_serverless, color="#a6a6a6", style="dashed", label="azure")
dot.edge(serverless, do_serverless, color="#a6a6a6", style="dashed", label="do")

dot.edge(analytics, aws_redshift, label="aws", color="#2e75b6")
dot.edge(analytics, aws_ml, label="aws", color="#2e75b6")
dot.edge(analytics, aws_sns, label="aws", color="#2e75b6")
dot.edge(analytics, aws_kinesis, label="aws", color="#2e75b6")
dot.edge(analytics, gcp_pubsub, label="google", color="#2e75b6")
dot.edge(analytics, gcp_dataflow, label="google", color="#2e75b6")
dot.edge(analytics, most_stub, color="#a6a6a6", style="dashed", label="others")

# Provider services -> response contract
for node in [
    aws_ec2, ali_ecs, gce, vultr, do_droplets,
    aws_ecs, gke, ali_containers,
    aws_ebs, ali_storage, gce_storage, s3, do_storage, vultr_storage,
    route53, ali_dns, gcp_dns, do_dns, vultr_dns,
    aws_lb, ali_lb, gcp_lb, do_lb,
    dynamodb, bigquery, bigtable,
    lambda_, gcf,
    aws_redshift, aws_ml, aws_sns, aws_kinesis, gcp_pubsub, gcp_dataflow,
]:
    dot.edge(node, resp, label="returns interface{}", color="#548235", style="dashed")

# Connect internal patterns to facade
dot.edge(facade, builder, color="#7f7f7f", style="dotted")
dot.edge(facade, typeswitch, color="#7f7f7f", style="dotted")

# Authentication flow: credentials -> provider auth -> provider services
dot.edge(cred_aws, aws_auth, color="#bf8f00", style="dotted")
dot.edge(cred_ali, ali_auth, color="#bf8f