from diagrams import Cloud, Shape, Node, Graph, Edge, Label, Rectangle, Text
from diagrams.aws.network import VPC
from diagrams.aws.compute import EC2Instance
from diagrams.aws.network import NLB
from diagrams.aws.security import IAM
from diagrams.aws.migration import Migration
from diagrams.programming.flowchart import Decision, Process, Input
from diagrams.aws.database import Aurora
from diagrams.aws.network import Route53
from diagrams.aws.management import Config
from diagrams.programming.flowchart import StartEnd

# Define the main components based on the metadata
# We model the architecture as a layered system with configuration, core logic, and infrastructure
# The diagram will show the flow from configuration to execution and the component interactions

# Create the main graph
graph = Graph("AWS-Traffic-Mirroring-Session-Manager", comment="Declarative State Architecture")

# Define the components as nodes
# Configuration Layer
config_vpc = Rectangle("config_vpc", label="config_vpc.py", color="skyblue", style="filled")
blacklist_cli = Rectangle("blacklist_cli", label="blacklist.py", color="lightgreen", style="filled")
whitelist_cli = Rectangle("whitelist_cli", label="whitelist.py", color="lightgreen", style="filled")
config_vpc_node = Rectangle("config_vpc_node", label="VPC Tags (MirrorTargetArn, EnrollmentMode)", color="skyblue", style="filled")

# Layer 1: Core Logic & Factory Pattern
tap_orchestrator = Rectangle("tap.py", label="tap.py (Orchestration)", color="lightcoral", style="filled")
spile_core = Rectangle("spile.py", label="spile.py (Core Engine)", color="lightgreen", style="filled")
spile_tapper = Rectangle("spile_tapper.py", label="spile_tapper.py (Discovery/Reconciliation)", color="lightgreen", style="filled")
tag_config = Rectangle("tag_config.py", label="tag_config.py (State Model)", color="lightyellow", style="filled")

# Layer 2: Infrastructure & Clients
ec2_api = Rectangle("ec2_api_client.py", label="ec2_api_client.py (Boto3 Client)", color="orange", style="filled")
nlb_factory = Rectangle("nlb_factory.py", label="nlb_factory.py (NLB Provisioning)", color="orange", style="filled")
sap_filter = Rectangle("sap_filter.py", label="sap_filter.py (Traffic Shaping)", color="orange", style="filled")
mirror_api = Rectangle("aws_api", label="AWS Traffic Mirror API", color="lightblue", style="filled")
ec2_metadata = Rectangle("ec2_metadata", label="EC2 Metadata Service", color="lightblue", style="filled")

# Layer 3: Infrastructure (Abstracted)
vpc_subnet = Cluster("vpc", label="VPC (AWS)", color="#87CEEB", fillcolor="#f0f0f0")
ec2_instances = Cluster("instances", label="EC2 Instances (Nitro)", color="#87CEEB", fillcolor="#f0f0f0")
nlb_target = Rectangle("nlb_target", label="Internal NLB", color="#90EE90", style="filled")
route53_target = Rectangle("route53_target", label="Route53 Target", color="#90EE90", style="filled")
mirroring_session = Shape("box", label="Traffic Mirror Session", color="#FFA07A", style="filled", direction="BT")

# Define connections and logic flow
# Configuration Phase
graph(config_vpc, tap_orchestrator, label="Reads", direction="BT")
graph(blacklist_cli, tap_orchestrator, label="Reads", direction="BT")
graph(whitelist_cli, tap_orchestrator, label="Reads", direction="BT")
graph(config_vpc_node, tap_orchestrator, label="Reads", direction="BT")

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
graph(ec2_instances, Decision("Is Instance Nitro?"), label="Check", direction="BT")
graph(ec2_instances, Decision("Is Blacklisted?"), label="Check", direction="BT")
graph(ec2_instances, Decision("Is Whitelisted?"), label="Check", direction="BT")
graph(Decision("Is Instance Nitro?"), Rectangle("Instance", label="Instance", color="lightblue", style="filled"), style="RightToLeft", direction="BT")
graph(Decision("Is Blacklisted?"), Rectangle("Instance", label="Instance", color="#FFB6C1", style="filled"), style="RightToLeft", direction="BT")
graph(Decision("Is Whitelisted?"), Rectangle("Instance", label="Instance", color="#90EE90", style="filled"), style="RightToLeft", direction="BT")

# Reconciliation and State Management
graph(spile_core, mirror_api, label="Creates/Updates", direction="BT")
graph(mirror_api, mirroring_session, label="Creates Session", direction="BT")
graph(mirroring_session, tap_orchestrator, label="Idempotent Check", direction="BT")
graph(mirroring_session, spile_core, label="Monitors State", direction="BT")

# Infrastructure Connections
graph(nlb_target, Route53, label="Targets Route53", direction="BT")
graph(Route53, nlb_target, label="Resolves to", direction="BT")
graph(nlb_target, mirroring_session, label="Mirror Target", direction="BT")

# Style and Labels
graph.add_edge(config_vpc, tap_orchestrator, label="Reads", style="dashed", color="gray", offset_y=0.5)
graph.add_edge(blacklist_cli, tap_orchestrator, label="Reads", style="dashed", color="gray", offset_y=1.5)
graph.add_edge(whitelist_cli, tap_orchestrator, label="Reads", style="dashed", color="gray", offset_y=2.5)
graph.add_edge(config_vpc_node, tap_orchestrator, label="Reads", style="dashed", color="gray", offset_y=3.5)
graph.add_edge(tap_orchestrator, spile_tapper, label="Triggers", style="solid", color="black")
graph.add_edge(spile_tapper, ec2_api, label="Uses", style="solid", color="black")
graph.add_edge(ec2_api, vpc_subnet, label="Accesses", style="dotted", color="gray")
graph.add_edge(vpc_subnet, ec2_instances, label="Contains", style="dotted", color="gray")
graph.add_edge(ec2_instances, Decision("Is Instance Nitro?"), label="Check", style="dashed", color="gray")
graph.add_edge(Decision("Is Instance Nitro?"), Rectangle("Instance", label="Instance", color="lightblue", style="filled"), style="RightToLeft", color="gray")
graph.add_edge(ec2_instances, Decision("Is Blacklisted?"), label="Check", style="dashed", color="gray")
graph.add_edge(Decision("Is Blacklisted?"), Rectangle("Instance", label="Instance", color="#FFB6C1", style="filled"), style="RightToLeft", color="gray")
graph.add_edge(ec2_instances, Decision("Is Whitelisted?"), label="Check", style="dashed", color="gray")
graph.add_edge(Decision("Is Whitelisted?"), Rectangle("Instance", label="Instance", color="#90EE90", style="filled"), style="RightToLeft", color="gray")
graph.add_edge(tap_orchestrator, nlb_factory, label="Checks/Creates", style="solid", color="black")
graph.add_edge(nlb_factory, nlb_target, label="Provisions", style="solid", color="black")
graph.add_edge(tap_orchestrator, sap_filter, label="Creates", style="solid", color="black")
graph.add_edge(sap_filter, nlb_target, label="Attaches to", style="dotted", color="gray")
graph.add_edge(spile_core, mirror_api, label="Creates/Updates", style="solid", color="black")
graph.add_edge(mirror_api, mirroring_session, label="Creates Session", style="solid", color="black")
graph.add_edge(mirroring_session, tap_orchestrator, label="Idempotent Check", style="dashed", color="gray")
graph.add_edge(mirroring_session, spile_core, label="Monitors State", style="dashed", color="gray")
graph.add_edge(nlb_target, Route53, label="Targets Route53", style="solid", color="black")
graph.add_edge(Route53, nlb_target, label="Resolves to", style="dotted", color="gray")
graph.add_edge(nlb_target, mirroring_session, label="Mirror Target", style="solid", color="black")

# Add legend and title
graph.legend([
    Rectangle("config_vpc", label="Config Layer", color="skyblue", style="filled"),
    Rectangle("spile_core", label="Core Logic", color="lightgreen", style="filled"),
    Rectangle("ec2_api", label="Infrastructure Client", color="orange", style="filled"),
    Rectangle("nlb_target", label="Infrastructure", color="#90EE90", style="filled"),
    Shape("box", label="Traffic Mirror Session", color="#FFA07A", style="filled", direction="BT"),
    Decision("Is Instance Nitro?"),
])

# Ensure the graph is rendered correctly
graph.render("aws_traffic_mirroring_session_manager", format="png")