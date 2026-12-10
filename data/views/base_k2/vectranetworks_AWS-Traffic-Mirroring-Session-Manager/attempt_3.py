import graphviz

dot = graphviz.Digraph(
    comment="AWS Traffic Mirroring Session Manager - Consolidated Report",
    name="aws-network-tap",
    format="png",
    graph_attr={
        "rankdir": "TB",
        "label": "AWS Traffic Mirroring Session Manager\nTag-driven, stateless management of VPC Traffic Mirroring Sessions on Nitro instances",
        "labelloc": "t",
        "fontsize": "12",
    },
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
)

# --- Layered design: top-level console scripts ---
tap = dot.node("tap", "tap.py\nOrchestration entry point\nIterates VPCs, delegates to SpileTapper", shape="box", style="rounded,filled", fillcolor="#dbeafe", color="#2563eb", penwidth="2")
config_vpc = dot.node("config_vpc", "config_vpc.py\nInteractive VPC mirroring configuration (targets, enrollment mode)", shape="box", style="rounded,filled", fillcolor="#dbeafe", color="#2563eb", penwidth="2")
blacklist = dot.node("blacklist", "blacklist.py\nInteractive per-instance tap opt-out", shape="box", style="rounded,filled", fillcolor="#dbeafe", color="#2563eb", penwidth="2")
whitelist = dot.node("whitelist", "whitelist.py\nInteractive per-instance tap opt-in", shape="box", style="rounded,filled", fillcolor="#dbeafe", color="#2563eb", penwidth="2")

# --- Package layer: aws_network_tap.models ---
models_pkg = dot.node("models_pkg", "aws_network_tap.models package", shape="box3d", fillcolor="#1e293b", color="#0f172a", penwidth="2")

# --- Core model components ---
ec2_api_client = dot.node("ec2_api_client", "ec2_api_client.py\nBoto3 wrapper: clients per class, VPC/subnet/instance/Target discovery, region detection (AWS_DEFAULT_REGION/AWS_REGION), central tagging", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
tag_config = dot.node("tag_config", "tag_config.py\nAWS tag business-logic models: whitelist/blacklist mutual exclusivity enforcement", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
spile = dot.node("spile", "spile.py\nTraffic Mirror Session management per ENI\nCreator-tag convention (Vectra:Tap) distinguishes tool-managed sessions", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
spile_tapper = dot.node("spile_tapper", "spile_tapper.py\nDiscovery of Nitro instances (FOREST_SPECIES: C5/M5/R5/T3)\nTap decisions: auto mode taps all running instances except blacklisted; whitelist mode taps only whitelisted (blacklist ignored)", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
sap_filter = dot.node("sap_filter", "sap_filter.py\nVectra Full Traffic + DNS filter\nCopies all traffic including amazon-dns network service", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
nlb_factory = dot.node("nlb_factory", "nlb_factory.py\nNlbFactory.find_or_create(): filter-or-create NLB provisioning\n(idempotent, syncs until ACTIVE)", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
nlb_target_factory = dot.node("nlb_target_factory", "nlb_target_factory.py\nNlbTargetFactory.find_or_create(): Traffic Mirror Target provisioning", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")
aws_tag = dot.node("aws_tag", "aws_tag.py\nTag serialization helpers to_dict/to_tags\nSentinel-based handling of set-to-false vs. unset", shape="box", style="rounded,filled", fillcolor="#e0f2fe", color="#0284c7", penwidth="1.5")

# --- AWS resources (external) ---
awslib = dot.node("awslib", "AWS APIs (boto3)", shape="cylinder", fillcolor="#f8fafc", color="#475569", penwidth="1.5")
vpc = dot.node("vpc", "VPC", shape="cylinder", fillcolor="#f8fafc", color="#475569", penwidth="1.5")
ec2_instance = dot.node("ec2_instance", "EC2 Nitro Instance\n(C5/M5/R5/T3 etc.)\nRunning / stopped lifecycle", shape="box3d", fillcolor="#f8fafc", color="#475569", penwidth="1.5")
nlb = dot.node("nlb", "AWS NLB\nTraffic Mirror Target", shape="box3d", fillcolor="#f8fafc", color="#475569", penwidth="1.5")
tms = dot.node("tms", "Traffic Mirror Session\n(tool-managed only, tagged Vectra:Tap)", shape="box3d", fillcolor="#f8fafc", color="#475569", penwidth="1.5")
vectra = dot.node("vectra", "Vectra Cognito Detect\ntarget (full traffic + DNS)", shape="ellipse", fillcolor="#ecfdf5", color="#059669", penwidth="2")

# --- Scripts layer ---
scripts = dot.node("scripts", "Console scripts (setup.py)", shape="box", fillcolor="#f8fafc", color="#64748b", penwidth="1.5")

# --- Entry point orchestration ---
tap_edge = dot.edge(tap, models_pkg, label="delegates to", color="#2563eb", penwidth="2")
config_edge = dot.edge(config_vpc, models_pkg, label="reads config", color="#2563eb", penwidth="1.5")
bl_edge = dot.edge(blacklist, models_pkg, label="opt-out", color="#2563eb", penwidth="1.5")
wl_edge = dot.edge(whitelist, models_pkg, label="opt-in", color="#2563eb", penwidth="1.5")

# --- Package internal dependencies ---
dot.edge(models_pkg, ec2_api_client, style="invis")
dot.edge(models_pkg, tag_config, style="invis")
dot.edge(models_pkg, spile, style="invis")
dot.edge(models_pkg, spile_tapper, style="invis")
dot.edge(models_pkg, sap_filter, style="invis")
dot.edge(models_pkg, nlb_factory, style="invis")
dot.edge(models_pkg, nlb_target_factory, style="invis")
dot.edge(models_pkg, aws_tag, style="invis")

dot.edge(tap, spile_tapper, label="iterates VPCs, runs SpileTapper", color="#2563eb", penwidth="2")
dot.edge(config_vpc, tag_config, label="enrollment config (mutual exclusivity)", color="#0284c7", penwidth="1.5")
dot.edge(blacklist, tag_config, label="sets tag", color="#0284c7", penwidth="1")
dot.edge(whitelist, tag_config, label="sets tag", color="#0284c7", penwidth="1")

# --- Discovery & AWS API flow ---
dot.edge(ec2_api_client, vpc, label="discovers VPCs/subnets/instances", color="#0284c7", penwidth="1.5")
dot.edge(ec2_api_client, ec2_instance, label="finds Nitro instances", color="#0284c7", penwidth="1.5")
dot.edge(ec2_api_client, nlb, label="access", color="#0284c7", style="dashed", penwidth="1")
dot.edge(ec2_api_client, awslib, label="boto3 calls", color="#64748b", style="dashed", penwidth="1.5")

# --- Tap lifecycle ---
dot.edge(spile_tapper, ec2_instance, label="Nitro discovery + tap decisions", color="#0284c7", penwidth="1.5")
dot.edge(spile, tms, label="creates/removes sessions\n(only tool-managed, Vectra:Tap)", color="#0284c7", penwidth="1.5")
dot.edge(spile_tapper, sap_filter, label="filter creation", color="#0284c7", penwidth="1.5")
dot.edge(sap_filter, nlb, label="traffic copied to NLB", color="#059669", penwidth="1.5")
dot.edge(nlb, vectra, label="forwarded to", color="#059669", penwidth="1.5")

# --- Infrastructure provisioning ---
dot.edge(nlb_factory, nlb, label="creates NLB", color="#0284c7", penwidth="1.5")
dot.edge(nlb_target_factory, tms, label="provides Traffic Mirror Target", color="#0284c7", penwidth="1.5")
dot.edge(aws_tag, tag_config, label="tag helpers", color="#0284c7", style="dotted", penwidth="1")
dot.edge(aws_tag, spile, label="tag serialization", color="#0284c7", style="dotted", penwidth="1")

# --- Scripts package placement ---
dot.edge(tap, scripts, style="invis")
dot.edge(config_vpc, scripts, style="invis")
dot.edge(blacklist, scripts, style="invis")
dot.edge(whitelist, scripts, style="invis")

# --- Self-healing annotation ---
heal = dot.node(
    "heal",
    "Self-healing:\nauto-heals after instance launches/removals\n(stopped -> un-tap, launched -> tap)",
    shape="note",
    fillcolor="#fef3c7",
    color="#b45309",
    fontsize="10",
)
dot.edge(spile_tapper, heal, style="invis")
dot.edge(heal, spile, label="reconciles", style="dashed", color="#b45309", penwidth="1.5")

# --- Legend ---
legend = dot.node(
    "legend",
    "Legend:\n"
    "  Blue = console scripts (orchestration)\n"
    "  Teal = models package (aws_network_tap.models)\n"
    "  Gray = AWS external resources (VPC, EC2 Nitro, NLB, TMS)\n"
    "  Green = external target\n"
    "  Solid = control flow / API calls\n"
    "  Dashed = AWS API access / notes\n"
    "  Yellow = self-healing behavior",
    shape="none",
    fontsize="9",
    fontcolor="#334155",
)
dot.edge(legend, tap, style="invis")

dot.render("aws_network_tap_architecture", cleanup=True)