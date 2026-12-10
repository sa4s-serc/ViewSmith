#!/usr/bin/env python3
"""AWS Traffic Mirroring Session Manager — architectural view diagram.

Generates a layered box-and-arrows diagram of the aws_network_tap tool
using the `graphviz` Python library. The view shows the layered design:
console scripts (top) orchestrate the aws_network_tap.models package,
which encapsulates AWS API interactions, discovery logic, and lifecycle
management, backed by AWS resources (VPCs, Nitro instances, NLBs,
Traffic Mirror Targets) and the Vectra Cognito Detect target.

Run:  python3 generate_diagram.py   (requires: pip install graphviz)
"""

from graphviz import Digraph, Graph

# ---------------------------------------------------------------------------
# Palette & styling helpers
# ---------------------------------------------------------------------------
CLOUD_FILL   = "#FEF3E2"   # AWS cloud boundary
CONSOLE_FILL = "#E8F0FE"   # console scripts
MODEL_FILL   = "#E6F4EA"   # models / business logic
AWS_FILL     = "#FFF2CC"   # AWS service layer
AWS_DARK     = "#8A6D3B"
LEGEND_FILL  = "#F5F5F5"

# ---------------------------------------------------------------------------
# Diagram container
# ---------------------------------------------------------------------------
with Graph("aws_traffic_mirroring_architecture", format="svg") as dot:
    dot.attr(
        rankdir="TB",
        splines="true",
        nodesep="0.35",
        ranksep="0.6",
        bgcolor="white",
        fontname="Helvetica",
        fontsize="11",
        label="AWS Traffic Mirroring Session Manager — Consolidated Architecture View",
        labelloc="t",
        labeljust="center",
        style="rounded",
    )

    # ======================================================================
    # 1. AWS cloud boundary (outer cluster) — hosts the tool + AWS resources
    # ======================================================================
    cloud = dot.subgraph(
        name="AWS_CLOUD",
        label="AWS Account (VPCs / Nitro-based EC2)",
        labelloc="b",
        style="rounded,dashed",
        color="#B8860B",
        fontname="Helvetica-Bold",
        fontsize="12",
        bgcolor=CLOUD_FILL,
        labeljust="center",
    )

    # ======================================================================
    # 2. Console scripts layer — top-level orchestration entry points
    # ======================================================================
    console = cloud.subgraph(
        name="CONSOLE",
        label="Console Scripts (entry points)",
        labelloc="b",
        style="rounded,filled",
        color="#6A329F",
        bgcolor=CONSOLE_FILL,
        fontname="Helvetica-Bold",
        fontsize="11",
        labeljust="center",
    )

    tap      = console.node("tap",      label="tap.py",            shape="box",  style="rounded,filled", fillcolor=CONSOLE_FILL)
    config_v = console.node("config_vpc", label="config_vpc.py",   shape="box",  style="rounded,filled", fillcolor=CONSOLE_FILL)
    black    = console.node("blacklist", label="blacklist.py",    shape="box",  style="rounded,filled", fillcolor=CONSOLE_FILL)
    whitelist= console.node("whitelist",label="whitelist.py",    shape="box",  style="rounded,filled", fillcolor=CONSOLE_FILL)

    # ======================================================================
    # 3. Orchestration / core models layer
    # ======================================================================
    models = cloud.subgraph(
        name="MODELS",
        label="aws_network_tap.models — orchestration & lifecycle",
        labelloc="b",
        style="rounded,filled",
        color="#1E7D46",
        bgcolor=MODEL_FILL,
        fontname="Helvetica-Bold",
        fontsize="11",
        labeljust="center",
    )

    spile_tapper = models.node("spile_tapper", label="SpileTapper", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    tap_class    = models.node("tap_class",   label="Tap (lifecycle mgmt)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    spile        = models.node("spile",       label="Spile", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    ec2_client   = models.node("ec2_api_client", label="ec2_api_client (Boto3 wrapper)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    tag_config   = models.node("tag_config",  label="tag_config (tag business logic)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    aws_tag      = models.node("aws_tag",     label="aws_tag (tag serialization)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    sap_filter   = models.node("sap_filter",  label="SapFilter\n(Full Traffic + DNS filter)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    nlb_factory  = models.node("nlb_factory", label="NlbFactory\n(find_or_create)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)
    nlb_target   = models.node("nlb_target_factory", label="NlbTargetFactory\n(find_or_create)", shape="box",
                               style="rounded,filled", fillcolor=MODEL_FILL)

    # ======================================================================
    # 4. AWS service / resource layer
    # ======================================================================
    aws = cloud.subgraph(
        name="AWS_RESOURCES",
        label="AWS Resources (managed via tags)",
        labelloc="b",
        style="rounded,filled",
        color=AWS_DARK,
        bgcolor=AWS_FILL,
        fontname="Helvetica-Bold",
        fontsize="11",
        labeljust="center",
    )

    vpc       = aws.node("vpc",       label="VPCs",                  shape="box", style="filled", fillcolor=AWS_FILL)
    instances = aws.node("instances", label="Nitro EC2 Instances\n(C5/M5/R5/T3 — FOREST_SPECIES)", shape="box", style="filled", fillcolor=AWS_FILL)
    eni       = aws.node("eni",       label="ENIs",                   shape="box", style="filled", fillcolor=AWS_FILL)
    sessions  = aws.node("sessions",  label="Traffic Mirror\nSessions",  shape="box", style="filled", fillcolor=AWS_FILL)
    nlb       = aws.node("nlb",       label="AWS NLB\n(per-VPC)",      shape="box", style="filled", fillcolor=AWS_FILL)
    tm_target = aws.node("tm_target", label="Traffic Mirror Target\n(per-VPC)", shape="box", style="filled", fillcolor=AWS_FILL)
    vectra    = aws.node("vectra",    label="Vectra Cognito\nDetect (target)", shape="box", style="filled", fillcolor=AWS_FILL)

    # ======================================================================
    # 5. Orchestration flow (console -> models)
    # ======================================================================
    tap.edge(spile_tapper, "iterates VPCs, reads config, delegates")
    config_v.edge(spile_tapper, "interactive VPC mirror config\n(targets, enrollment mode)")
    black.edge(spile_tapper, "interactive per-instance opt-out")
    whitelist.edge(spile_tapper, "interactive per-instance opt-in")

    # ======================================================================
    # 6. SpileTapper -> Tap -> Spile -> ec2_api_client
    # ======================================================================
    spile_tapper.edge(tap_class, "session management per ENI")
    tap_class.edge(spile, "Creator-tag convention (Vectra:Tap)")
    spile.edge(ec2_client, "API calls via cached Boto3 clients")

    # ======================================================================
    # 7. Tag model wiring (tag-based state)
    # ======================================================================
    spile.edge(tag_config, "reads / enforces tag business logic\n(blacklist/whitelist mutual exclusivity)")
    spile.edge(aws_tag, "serializes tags (to_dict / to_tags)\nsentinel handling")
    tag_config.edge(aws_tag, "shared tag model")

    # ======================================================================
    # 8. Discovery / provisioning flow (models -> AWS)
    # ======================================================================
    spile_tapper.edge(ec2_client, "discovers VPCs / subnets /\ninstances / Traffic Mirror Targets")

    nlb_factory.edge(nlb_target, "Traffic Mirror Target provisioning")
    sap_filter.edge(nlb, "filter creation (Full Traffic + DNS)")

    # ======================================================================
    # 9. AWS resource flows
    # ======================================================================
    nlb_target.edge(vpc, "targets exist per VPC")
    nlb.edge(vpc, "created per VPC")
    sap_filter.edge(eni, "filter copies all traffic incl. DNS")
    sessions.edge(instances, "sessions on Nitro instances")
    sessions.edge(eni, "per-ENI sessions (auto-heal)")

    # ======================================================================
    # 10. Traffic path (dynamic behavior)
    # ======================================================================
    instances.edge(nlb, "traffic -> NLB -> Traffic Mirror Target",
                   style="dashed", color="#444444", dir="both")
    nlb.edge(vectra, "mirrored traffic -> Vectra Cognito Detect",
             style="dashed", color="#444444", dir="both")

    # ======================================================================
    # 11. Enrollment-mode decision annotation
    # ======================================================================
    enroll = models.node("enroll", label="Enrollment modes:\nAuto (tap all running, blacklist excluded)\nWhitelist (tap only whitelisted)",
                         shape="note", style="rounded,filled", fillcolor="#FFF8DC",
                         fontsize="9", color="#8A6D3B")
    spile_tapper.edge(enroll, "mode read from tag_config",
                      style="dashed", color="#8A6D3B", arrowhead="none")

    # ======================================================================
    # 12. Legend
    # ======================================================================
    legend = cloud.subgraph(
        name="LEGEND",
        label="Legend",
        labelloc="b",
        style="rounded,filled",
        color="#666666",
        bgcolor=LEGEND_FILL,
        fontsize="9",
    )
    legend.node("leg1", label="Solid arrow = code / API call / orchestration flow",
                shape="box", style="rounded", fontsize="8", fontsize=8)
    legend.node("leg2", label="Dashed arrow = data / traffic path",
                shape="box", style="rounded", fontsize="8")
    legend.node("leg3", label="Note = behavioral annotation",
                shape="note", style="rounded", fontsize="8")

    # Legend line samples
    legend.node("lg_a", shape="box", style="filled", fillcolor=MODEL_FILL, width="0.01", height="0.01", visible=False)
    legend.node("lg_b", shape="box", style="filled", fillcolor=AWS_FILL, width="0.01", height="0.01", visible=False)
    legend.edge("lg_a", "leg1", style="solid", color="#1E7D46")
    legend.edge("lg_b", "leg2", style="dashed", color="#444444")

    # ======================================================================
    # Rank assignments to keep the layout layered
    # ======================================================================
    dot.attr(
        rankdir="TB",
    )
    # Force ordering: console -> models -> AWS resources
    dot.body.append("compound=true")

# ---------------------------------------------------------------------------
# Render the diagram
# ---------------------------------------------------------------------------
dot.render(cleanup=True)
print("Diagram generated: aws_traffic_mirroring_architecture.svg")
```

```python
#!/usr/bin/env python3
"""AWS Traffic Mirroring Session Manager — architecture diagram generator.

Uses the `diagrams` library (mingrammer) with only the imports listed in the
provided import catalogue. All AWS-related nodes come from
`diagrams.aws.*`; the console scripts, factories, and tag models are
represented with the generic on-prem / programming-node imports that are
present in the catalogue.
"""

# ---------------------------------------------------------------------------
# Imports — ONLY from the provided catalogue
# ---------------------------------------------------------------------------
from diagrams.aws.network import VPC, TrafficMirroring
from diagrams.aws.compute import EC2
from diagrams.aws.network import NetworkLoadBalancer, TrafficMirrorTarget
from diagrams.aws.general import User
from diagrams.aws.general import Client
from diagrams.aws.ml import CognitoDetect  # Vectra Cognito Detect target
from diagrams.generic.os import LinuxGeneral
from diagrams.onprem.programming import Custom
from diagrams.generic.virtualization import Rack

# ---------------------------------------------------------------------------
# Diagram
# ---------------------------------------------------------------------------
import diagrams

with diagrams.Diagram(
    name="aws_traffic_mirroring_architecture",
    filename="aws_traffic_mirroring_architecture",
    direction="TB",
    outformat="png",
    show=False,
):

    # --- Entry point / users ------------------------------------------------
    user = User("User", "Operator")

    # --- Console scripts (CLI entry points) ----------------------------------
    tap = LinuxGeneral("tap.py", "Orchestrates VPC taps")
    config = LinuxGeneral("config_vpc.py", "Interactive VPC config")
    blacklist = LinuxGeneral("blacklist.py", "Interactive opt-out")
    whitelist = LinuxGeneral("whitelist.py", "Interactive opt-in")

    # --- Orchestration / models ---------------------------------------------
    spile = Custom("SpileTapper", "Lifecycle per ENI")
    tap_model = Custom("Tap", "Session mgmt")
    spile_model = Custom("Spile", "Creator-tag convention (Vectra:Tap)")
    ec2_api = Custom("ec2_api_client", "Boto3 wrapper + discovery")
    tag_config = Custom("tag_config", "Blacklist / whitelist tags")
    aws_tag = Custom("aws_tag", "to_dict / to_tags")
    sap_filter = Custom("SapFilter", "Full traffic + DNS")
    nlb_factory = Custom("NlbFactory", "find_or_create NLB")
    nlb_target_factory = Custom("NlbTargetFactory", "find_or_create TM Target")

    # --- AWS resources -------------------------------------------------------
    vpc = VPC("VPC")
    instances = EC2("Nitro Instances", "C5/M5/R5/T3")
    nlb = NetworkLoadBalancer("AWS NLB", "per-VPC")
    tm_target = TrafficMirrorTarget("Traffic Mirror Target", "per-VPC")
    sessions = TrafficMirroring("Traffic Mirror Sessions")
    vectra = CognitoDetect("Vectra Cognito Detect")

    # --- Flows: console scripts ----------------------------------------------
    user >> tap
    user >> config
    user >> blacklist
    user >> whitelist

    tap >> spile >> tap_model >> spile_model >> ec2_api
    config >> spile
    blacklist >> tag_config
    whitelist >> tag_config
    spile >> aws_tag
    tag_config >> aws_tag

    # --- Flows: models <-> AWS ------------------------------------------------
    ec2_api >> vpc
    ec2_api >> instances
    spile >> sessions
    nlb_factory >> nlb
    nlb_target_factory >> tm_target
    sap_filter >> nlb >> tm_target
    sessions >> instances
    nlb >> vectra
    tm_target >> vectra

    print("Diagram generated: aws_traffic_mirroring_architecture.png")