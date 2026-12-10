import os
import sys
from typing import List, Optional, Tuple

from graphviz import Digraph


def render_diagram() -> Digraph:
    """Render the architectural diagram for the orchsym_runtime repository."""
    dot = Digraph(
        name="orchsym_runtime_architecture",
        format="png",
        graph_attr={
            "rankdir": "TB",
            "splines": "ortho",
            "fontname": "Helvetica",
            "fontsize": "12",
            "nodesep": "0.6",
            "ranksep": "0.9",
            "bgcolor": "#ffffff",
        },
        node_attr={
            "shape": "box",
            "style": "rounded,filled",
            "fontname": "Helvetica",
            "fontsize": "10",
            "margin": "0.25,0.15",
        },
        edge_attr={
            "fontname": "Helvetica",
            "fontsize": "9",
            "arrowsize": "0.8",
        },
    )

    # ------------------------------------------------------------------
    # Styles
    # ------------------------------------------------------------------
    def layer_style(name: str, color: str) -> None:
        dot.node(name, "", shape="box3d", style="rounded,filled", fillcolor=color, width="0", height="0", penwidth="2", fontcolor="white", fontsize="10")

    # ------------------------------------------------------------------
    # Layers
    # ------------------------------------------------------------------
    layer_style("Orchsym", "#1f77b4")
    layer_style("NiFiCore", "#2ca02c")
    layer_style("Extensions", "#ff7f0e")
    layer_style("Tooling", "#d62728")
    layer_style("Cluster", "#9467bd")

    # ------------------------------------------------------------------
    # Nodes
    # ------------------------------------------------------------------
    orchsym_nodes = [
        ("Orchsym", "OrchestrSym Layer"),
        ("Orchsym-UDC", "orchsym-udc\n(API + Manager)"),
        ("Orchsym-NAR", "orchsym-nars\n(packaging)"),
        ("Orchsym-Ver", "orchsym-ver\n(version)"),
        ("Orchsym-Rs", "orchsym-resources"),
        ("Orchsym-APIs", "Orchsym APIs\n(+ usage data)"),
        ("Orchsym-Run", "OrchsymRuntime\n(extends RunNiFi)"),
        ("Orchsym-Sec", "Orchsym IAA providers\n(identity/auth)"),
    ]

    core_nodes = [
        ("FlowCtrl", "FlowController\n(god object)"),
        ("FlowGroup", "StandardProcessGroup"),
        ("FlowSync", "StandardFlowSynchronizer"),
        ("Auth", "StandardManagedAuthorizer\n(+ File providers)"),
        ("WAL", "WALI Write-Ahead Log"),
        ("Repo", "Repository Pattern\n(Content/FlowFile/Provenance)"),
        ("Queue", "StandardFlowFileQueue"),
        ("Session", "StandardProcessSession"),
        ("Spi", "ServiceLoader SPI\n(state/content)"),
        ("Prov", "ProvenanceEventConsumer"),
        ("Metrics", "Ambari Metrics\n(MetricBuilder)"),
    ]

    ext_nodes = []

    tool_nodes = [
        ("Tool-Mock", "nifi-mock\n(test runner)"),
        ("Tool-Archetype", "nifi-maven-archetypes"),
        ("Tool-Jenkins", "Jenkinsfile\n(CI/CD)"),
        ("Tool-AppVeyor", "AppVeyor"),
        ("Tool-Travis", "Travis (locale-aware)"),
        ("Tool-Admin", "nifi-toolkit-admin\n(Groovy CLI)"),
        ("Tool-Config", "nifi-toolkit-encrypt-config\n(PBE→AES-GCM)"),
        ("Tool-TLS", "nifi-toolkit-tls\n(shared-HMAC)"),
        ("Tool-ZK", "nifi-toolkit-zookeeper-migrator"),
        ("Tool-Flow", "nifi-toolkit-flowanalyzer"),
        ("Tool-S2S", "nifi-toolkit-s2s"),
    ]

    cluster_nodes = [
        ("Replicator", "ThreadPoolRequestReplicator\n(OkHttp, 150-Continue)"),
        ("Merger", "ComponentEntityMerger"),
        ("ZooK", "ZooKeeperStateServer\n(Curator leader election)"),
        ("ZK-Lease", "Leader lease\n(50×100ms)"),
        ("Firewall", "ZooKeeper firewall\n(CIDR/hostname)"),
        ("Vote", "PopularVoteFlowElection"),
        ("S2S", "Site-to-Site\n(socket v1-6 / REST)"),
        ("NIO", "NIO thread pools\n(leaky bucket)"),
        ("FH", "Two-phase commit\n(FINISH→CONFIRM)"),
    ]

    # ------------------------------------------------------------------
    # External integrations (NAR bundles)
    # ------------------------------------------------------------------
    integrations = [
        ("Kafka", "Kafka bundle\n(0.8-1.0)"),
        ("Hive", "Hive bundle\n(1.x/3.x)"),
        ("ES", "Elasticsearch bundle\n(5.x)"),
        ("MongoDB", "MongoDB bundle\n(service+processors)"),
        ("Redis", "Redis bundle\n(pool/JSON state)"),
        ("HBase", "HBase bundle\n(Get/Put/Delete)"),
        ("HDFS", "HDFS+Hive\n(fetch/put records)"),
        ("Avro", "ConvertCSV/JSONToAvro\n(Record bridge)"),
        ("Excel", "ConvertExcelToCSV\n(xlsx only)"),
        ("Media", "ExtractImageMetadata\n(EXIF/IPTC/XMP)"),
        ("Parquet", "Fetch/Put Parquet\n(zstd/snappy)"),
        ("LDAP", "LDAP IAA\n(START_TLS)"),
        ("Ranger", "RangerNiFiAuthorizer\n(REST cache)"),
        ("Kite", "Kite dataset\n(store/convert)"),
    ]

    # ------------------------------------------------------------------
    # Build nodes
    # ------------------------------------------------------------------
    for name, label in orchsym_nodes + core_nodes + ext_nodes + tool_nodes + cluster_nodes:
        dot.node(name, label)

    for name, label in integrations:
        dot.node(name, label, fillcolor="#f0e68c", style="rounded,filled")

    # ------------------------------------------------------------------
    # Edges
    # ------------------------------------------------------------------
    def add_edges(edges: List[Tuple[str, str, str, Optional[str], Optional[str]]]) -> None:
        for edge in edges:
            src, dst, label = edge[0], edge[1], edge[2]
            color = edge[3] if len(edge) > 3 else None
            style = edge[4] if len(edge) > 4 else "solid"
            dot.edge(src, dst, label=label, color=color, style=style)

    # Within Orchsym layer
    add_edges([
        ("Orchsym", "Orchsym-UDC", "", "#1f77b4", "solid"),
        ("Orchsym", "Orchsym-NAR", "", "#1f77b4", "solid"),
        ("Orchsym", "Orchsym-Ver", "", "#1f77b4", "solid"),
        ("Orchsym", "Orchsym-Rs", "", "#1f77b4", "solid"),
        ("Orchsym-UDC", "Orchsym-APIs", "collects usage", "#1f77b4", "dashed"),
        ("Orchsym-UDC", "Orchsym-Sec", "external auth", "#1f77b4", "dashed"),
        ("Orchsym-Rs", "Orchsym-NAR", "packages NARs", "#1f77b4", "solid"),
        ("Orchsym", "Orchsym-Run", "extends RunNiFi", "#1f77b4", "solid"),
    ])

    # Core NiFi
    add_edges([
        ("FlowCtrl", "FlowGroup", "manages", "#2ca02c", "solid"),
        ("FlowCtrl", "FlowSync", "synchronizes", "#2ca02c", "solid"),
        ("FlowCtrl", "Auth", "authorizes", "#2ca02c", "solid"),
        ("FlowCtrl", "WAL", "persists flow", "#2ca02c", "solid"),
        ("FlowCtrl", "Repo", "repository pattern", "#2ca02c", "solid"),
        ("FlowCtrl", "Queue", "queues FlowFiles", "#2ca02c", "solid"),
        ("FlowCtrl", "Session", "executes processors", "#2ca02c", "solid"),
        ("FlowCtrl", "Spi", "pluggable via SPI", "#2ca02c", "dashed"),
        ("WAL", "Prov", "provenance", "#2ca02c", "dashed"),
        ("Repo", "Prov", "provenance events", "#2ca02c", "dashed"),
        ("Metrics", "FlowCtrl", "reports metrics", "#2ca02c", "dashed"),
    ])

    # Cross-layer: Orchsym -> Core
    add_edges([
        ("Orchsym-Run", "FlowCtrl", "orchestrates NiFi", "#1f77b4", "bold"),
        ("Orchsym-Sec", "Auth", "extends authorizer", "#1f77b4", "dashed"),
        ("Orchsym-UDC", "FlowCtrl", "usage collection", "#1f77b4", "dashed"),
    ])

    # NAR bundles -> Core
    add_edges([
        (n, "FlowCtrl", "processor", "#ff7f0e", "solid") for n, _ in integrations
    ])

    # Cluster layer
    add_edges([
        ("ZooK", "ZK-Lease", "leader election", "#9467bd", "solid"),
        ("ZooK", "Firewall", "security", "#9467bd", "dashed"),
        ("FlowCtrl", "Replicator", "replicates requests", "#9467bd", "solid"),
        ("Replicator", "Merger", "merges state", "#9467bd", "solid"),
        ("Merger", "Vote", "flow election", "#9467bd", "dashed"),
        ("S2S", "FlowCtrl", "site-to-site", "#9467bd", "solid"),
        ("S2S", "Metrics", "peer metrics", "#9467bd", "dashed"),
        ("NIO", "S2S", "thread pools", "#9467bd", "solid"),
        ("FH", "S2S", "two-phase commit", "#9467bd", "dashed"),
    ])

    # Tooling layer
    add_edges([
        ("Tool-Mock", "FlowCtrl", "test lifecycle", "#d62728", "dashed"),
        ("Tool-Archetype", "Orchsym-NAR", "scaffolds NARs", "#d62728", "dashed"),
        ("Tool-Jenkins", "Orchsym-Rs", "builds runtime-ce", "#d62728", "dashed"),
        ("Tool-Admin", "Orchsym-Rs", "migrates flows", "#d62728", "dashed"),
        ("Tool-Config", "Repo", "encrypts config", "#d62728", "dashed"),
        ("Tool-TLS", "FlowCtrl", "TLS support", "#d62728", "dashed"),
        ("Tool-ZK", "ZooK", "ZK migration", "#d62728", "dashed"),
        ("Tool-Flow", "FlowCtrl", "flow analyzer", "#d62728", "dashed"),
        ("Tool-S2S", "S2S", "S2S toolkit", "#d62728", "dashed"),
    ])

    # ------------------------------------------------------------------
    # Legend
    # ------------------------------------------------------------------
    dot.node("Legend", "", shape="plaintext", width="0", height="0")
    dot.node("Legend-Orchsym", label="Orchsym layer (custom enterprise layer)", fillcolor="#1f77b4", style="rounded,filled", fontsize="8")
    dot.node("Legend-Core", label="Core NiFi framework", fillcolor="#2ca02c", style="rounded,filled", fontsize="8")
    dot.node("Legend-EXT", label="NAR integration bundles", fillcolor="#f0e68c", style="rounded,filled", fontsize="8")
    dot.node("Legend-Cluster", label="Orchestration & cluster layer", fillcolor="#9467bd", style="rounded,filled", fontsize="8")
    dot.node("Legend-Tool", label="Tooling & CI/CD", fillcolor="#d62728", style="rounded,filled", fontsize="8")

    # Legend edges (invisible anchors)
    dot.edge("Legend", "Legend-Orchsym", style="invis")
    dot.edge("Legend", "Legend-Core", style="invis")
    dot.edge("Legend", "Legend-EXT", style="invis")
    dot.edge("Legend", "Legend-Cluster", style="invis")
    dot.edge("Legend", "Legend-Tool", style="invis")

    # ------------------------------------------------------------------
    # Rendering
    # ------------------------------------------------------------------
    out = "orchsym_runtime_architecture"
    dot.render(filename=out, cleanup=True)
    return dot


def main() -> None:
    graph = render_diagram()
    graph.render(filename="orchsym_runtime_architecture", cleanup=True)
    print("Architecture diagram rendered: orchsym_runtime_architecture.png")
    if os.path.exists("orchsym_runtime_architecture.png"):
        print("  Size:", os.path.getsize("orchsym_runtime_architecture.png"), "bytes")


if __name__ == "__main__":
    main()