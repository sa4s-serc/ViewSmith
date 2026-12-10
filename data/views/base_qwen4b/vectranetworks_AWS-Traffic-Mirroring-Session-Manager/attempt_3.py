from diagrams.aws.network import VPC
from diagrams.aws.compute import EC2Instance, EC2Instances
from diagrams.aws.network import NLB
from diagrams.aws.security import IAM
from diagrams.aws.migration import Migration
from diagrams.programming.flowchart import Decision, Process, Input, StartEnd
from diagrams.aws.database import Aurora
from diagrams.aws.network import Route53
from diagrams.aws.management import Config
from diagrams.programming.flowchart import StartEnd

# Define the main components based on the metadata
# We model the architecture as a layered system with configuration, core logic, and infrastructure

# Create the main graph
graph = Graph("AWS-Traffic-Mirroring-Session-Manager", comment="Declarative State Architecture")

# Define the components as nodes
# Configuration Layer
config_vpc_node = Process("config_vpc", label="config_vpc.py", color="skyblue", style="filled")
blacklist_cli = Process("blacklist", label="blacklist.py", color="lightgreen", style="filled")
whitelist_cli = Process("whitelist", label="whitelist.py", color="lightgreen", style="filled")
vpc_tags = Process("VPC Tags", label="MirrorTargetArn, EnrollmentMode", color="skyblue", style="filled")

# Layer 1: Core Logic & Factory Pattern
tap_orchestrator = Process("tap.py", label="tap.py (Orchestration)", color="lightcoral", style="filled")
spile_core = Process("spile.py", label="spile.py (Core Engine)", color="lightgreen", style="filled")
spile_tapper = Process("spile_tapper.py", label="spile_tapper.py (Discovery/Reconciliation)", color="lightgreen", style="filled")
tag_config = Process("tag_config.py", label="tag_config.py (State Model)", color="lightyellow", style="filled")

# Layer 2: Infrastructure & Clients
ec2_api = Process("ec2_api_client.py", label="ec2_api_client.py (Boto3 Client)", color="orange", style="filled")
nlb_factory = Process("nlb_factory.py", label="nlb_factory.py (NLB Provisioning)", color="orange", style="filled")
sap_filter = Process("sap_filter.py", label="sap_filter.py (Traffic Shaping)", color="orange", style="filled")
aws_api = Process("AWS Traffic Mirror API", label="AWS Traffic Mirror API", color="lightblue", style="filled")
ec2_metadata = Process("EC2 Metadata", label="EC2 Metadata Service", color="lightblue", style="filled")

# Layer 3: Infrastructure (Abstracted)
vpc_subnet = VPC("vpc", label="VPC (AWS)", color="#87CEEB", fillcolor="#f0f0f0")
ec2_instances = EC2Instances("instances", label="EC2 Instances (Nitro)", color="#87CEEB", fillcolor="#f0f0f0")
nlb_target = NLB("nlb_target", label="Internal NLB", color="#90EE90", style="filled")
route53_target = Route53("route53_target", label="Route53 Target", color="#90EE90", style="filled")
mirroring_session = EC2Instance("mirror_session", label="Traffic Mirror Session", color="#FFA07A", style="filled")

# Define connections and logic flow
# Configuration Phase
graph(config_vpc_node, tap_orchestrator, label="Reads", direction="BT")
graph(blacklist_cli, tap_orchestrator, label="Reads", direction="BT")
graph(whitelist_cli, tap_orchestrator, label="Reads", direction="BT")
graph(vpc_tags, tap_orchestrator, label="Reads", direction="BT")

# Core Logic Flow
graph(tap_orchestrator, spile_tapper, label="Triggers", direction="BT")
graph(spile_tapper, spile_core, style="BelongsTo", label="Delegates to", direction="BT")
graph(spile_core, spile_tapper, style="BelongsTo", label="Uses", direction="BT")
graph(spile_tapper, tag_config, label="Validates", direction="BT")

# Infrastructure Provisions
graph(tap_orchestrator, nlb_factory, label="Checks/Creates", direction="BT")
graph(nlb_factory, nlb_target, label="Provisions", direction="BT")
graph(tap_orchestrator, sap_filter, label="Creates", direction="BT")
graph(sap_filter, nlb_target, label="Attaches to", direction="BT")

# Discovery and Filtering Logic
graph(spile_tapper, ec2_api, label="Iterates", direction="BT")
graph(ec2_api, ec2_metadata, label="Consults", direction="BT")
graph(ec2_api, vpc_subnet, label="Accesses", direction="BT")
graph(vpc_subnet, ec2_instances, label="Contains", direction="BT")

# Decision Logic for Filtering
graph(ec2_instances, Decision("Is Nitro?"), label="Check", direction="BT")
graph(ec2_instances, Decision("Whitelist/Blacklist?"), label="Check", direction="BT")
graph(Decision("Is Nitro?"), EC2Instance("Instance", label="Eligible Instance", color="lightblue", style="filled"), style="RightToLeft", direction="BT")
graph(Decision("Whitelist/Blacklist?"), EC2Instance("Instance", label="Excluded Instance", color="#FFB6C1", style="filled"), style="RightToLeft", direction="BT")

# Reconciliation and State Management
graph(spile_core, aws_api, label="Creates/Updates", direction="BT")
graph(aws_api, mirroring_session, label="Creates Session", direction="BT")
graph(mirroring_session, tap_orchestrator, label="Idempotent Check", direction="BT")
graph(mirroring_session, spile_core, label="Monitors State", direction="BT")

# Infrastructure Connections
graph(nlb_target, route53_target, label="Targets", direction="BT")
graph(route53_target, nlb_target, label="Resolves to", direction="BT")
graph(nlb_target, mirroring_session, label="Mirror Target", direction="BT")

# Add legend and title
graph.legend([
    Process("config_vpc_node", label="Config Layer", color="skyblue", style="filled"),
    Process("spile_core", label="Core Logic", color="lightgreen", style="filled"),
    Process("ec2_api", label="Infrastructure Client", color="orange", style="filled"),
    Process("nlb_target", label="Infrastructure", color="#90EE90", style="filled"),
    EC2Instance("mirror_session", label="Traffic Mirror Session", color="#FFA07A", style="filled"),
    Decision("Is Nitro?"),
])

# Ensure the graph is rendered correctly
graph.render("aws_traffic_mirroring_session_manager", format="png")