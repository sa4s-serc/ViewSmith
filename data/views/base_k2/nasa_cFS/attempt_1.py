from graphviz import Digraph

graph = Digraph(
    name="cFS_Bundle_Architecture",
    description="NASA cFS Bundle Repository - Consolidated Architecture View",
    format="png",
    graph_attr={
        "rankdir": "LR",
        "fontname": "Arial",
        "fontsize": "12",
        "label": "NASA cFS Bundle Repository - Meta-Repository Architecture",
        "labelloc": "t",
        "bgcolor": "white",
        "splines": "true",
        "nodesep": "0.6",
        "ranksep": "1.0",
    },
    node_attr={
        "shape": "box",
        "style": "rounded,filled",
        "fontname": "Arial",
        "fontsize": "10",
        "margin": "0.25,0.15",
    },
    edge_attr={
        "fontname": "Arial",
        "fontsize": "9",
        "arrowhead": "vee",
        "color": "#555555",
    },
)

# Styling for node categories
framework_style = "rounded,filled"
bundle_style = "box,filled"
test_style = "box,dashed,filled"
ci_style = "ellipse,filled"

def add_node(graph, id, label, category="framework", color="#E8F0FE", fill="#F5F7FF", style=None):
    """Add a node with category-based styling."""
    if category == "bundle":
        style = bundle_style
    elif category == "test":
        style = test_style
    elif category == "ci":
        style = ci_style
    else:
        style = framework_style
    graph.node(
        id,
        label=label,
        fillcolor=fill,
        style=style,
        color="#1F4E79" if category != "test" else "#1F4E79",
        penwidth="1.2" if category != "ci" else "1.0",
    )
    return id

def add_edge(graph, source, target, label="", color="#1F4E79", style="-"):
    """Add a connector edge with optional label."""
    graph.edge(
        source,
        target,
        label=label,
        color=color,
        fontcolor=color,
        fontname="Arial",
        fontsize="9",
        arrowhead="vee",
        style=style,
    )
    return graph

# =========================
# META-REPOSITORY LAYER
# =========================
bundle_node = add_node(
    graph, "bundle", "cFS Bundle Repository\n(Version Pinning Meta-Repository)\nApache 2.0 License",
    category="bundle",
    color="#1F4E79",
    fill="#E3F2FD",
)

# =========================
# FRAMEWORK COMPONENTS
# =========================
cfe_node = add_node(
    graph, "cfe", "cFE (Core Flight Executive)\nCore services:\n  - Startup\n  - Telemetry\n  - Command Processing\n  - Event Dispatch\n  - Scheduling",
    color="#B3E5FC", fill="#F5F5F5",
)
osal_node = add_node(
    graph, "osal", "OSAL (Operating System\nAbstraction Layer)\nPlatform abstraction\nfor OS primitives",
    color="#B3E5FC", fill="#F5F5F5",
)
psp_node = add_node(
    graph, "psp", "PSP (Platform Support\nPackage)\nHardware/OS specific\nsupport layer",
    color="#B3E5FC", fill="#F5F5F5",
)

# =========================
# LAB APPLICATIONS
# =========================
ci_lab_node = add_node(
    graph, "ci_lab", "ci_lab\nCommand Ingest Application",
    color="#E8F5E9", fill="#F5F5F5",
)
to_lab_node = add_node(
    graph, "to_lab", "to_lab\nTelemetry Output App",
    color="#E8F5E9", fill="#F5F5F5",
)
sch_lab_node = add_node(
    graph, "sch_lab", "sch_lab\nScheduler Lab Application",
    color="#E8F5E9", fill="#F5F5F5",
)
sample_app_node = add_node(
    graph, "sample_app", "Sample Application\n(ci_lab / to_lab / sch_lab\ntest targets)",
    color="#E8F5E9", fill="#F5F5F5",
)

# =========================
# TOOLS
# =========================
ground_system_node = add_node(
    graph, "ground_system", "cFS-GroundSystem\nPyQt-based ground station\n(telemetry & command)",
    color="#FFF3E0", fill="#F5F5F5",
)
elf2cfetbl_node = add_node(
    graph, "elf2cfetbl", "elf2cfetbl\nELF-to-Command Table\nConverter",
    color="#FFF3E0", fill="#F5F5F5",
)
tblcrctool_node = add_node(
    graph, "tblCRCTool", "tblCRCTool\nCommand Table CRC\nChecker",
    color="#FFF3E0", fill="#F5F5F5",
)

# =========================
# TESTING INFRASTRUCTURE
# =========================
native_test_node = add_node(
    graph, "native_test", "Native Linux Testing\nDebug/Release builds\n+ unit tests\n+ coverage gate (lcov)",
    category="test",
    color="#4CAF50", fill="#F1F8E9",
)
rtems_test_node = add_node(
    graph, "rtems_test", "RTEMS Testing\nCross-compile (4.11/5)\nQEMU functional tests\nnetwork emulation",
    category="test",
    color="#4CAF50", fill="#F1F8E9",
)
startup_test_node = add_node(
    graph, "startup_test", "Startup Verification\nCFE_ES_Main -> OPERATIONAL\nwarn|err|fail in logs = fail",
    category="test",
    color="#4CAF50", fill="#F1F8E9",
)

# =========================
# CI/CD WORKFLOWS
# =========================
wf_build = add_node(
    graph, "wf_build", "build-cfs.yml\nNative build verification",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
wf_rtems = add_node(
    graph, "wf_rtems", "build-cfs-rtems4.11.yml\nbuild-cfs-rtems5.yml\nCross-compile + QEMU testing",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
wf_deprecated = add_node(
    graph, "wf_deprecated", "build-cfs-deprecated.yml\nOMIT_DEPRECATED=false\n(Phasing out)",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
wf_analysis = add_node(
    graph, "wf_analysis", "Static Analysis Workflows\ncodeql / cppcheck / MISRA\nSARIF upload to Security tab",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
wf_format = add_node(
    graph, "wf_format", "format-check.yml\nclang-format + commit message\nvalidation",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
wf_docs = add_node(
    graph, "wf_docs", "Documentation Workflows\nbuild-documentation.yml\nbuild-deploy-doc.yml\nDoxygen -> PDF -> gh-pages",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
wf_coverage = add_node(
    graph, "wf_coverage", "unit-test-coverage.yml\nCoverage-based quality gate",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)

# =========================
# BUILD SYSTEM
# =========================
build_system_node = add_node(
    graph, "build_system", "Build System (cFE CMake/Make)\nmake SIMULATION=native prep\nmake install\n-> core-cpu1 executable",
    color="#9E9E9E", fill="#F5F5F5",
)

# =========================
# REUSABLE INFRASTRUCTURE
# =========================
common_make_node = add_node(
    graph, "common_make", "Reusable Rules\n.github/scripts/\ncommon-test.mk, rtems-test.mk",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)
ccb_node = add_node(
    graph, "ccb", "CCB Agenda Generator\ncreate_ccb_agenda.py\nAggregates PRs across\n12 cFS repositories",
    category="ci",
    color="#FF9800", fill="#FFF8E1",
)

# =========================
# ARCHITECTURAL CONCEPTS
# =========================
version_pin_node = add_node(
    graph, "version_pin", "Version Management\nVersioning by submodule pinning\nto main branches",
    color="#4FC3F7", fill="#F5F5F5",
)
integration_node = add_node(
    graph, "integration", "Canonical Integration Point\nSingle repository interface\nfor unified build/test/maintain",
    color="#4FC3F7", fill="#F5F5F5",
)

# =========================
# LEGEND
# =========================
legend_group = graph.node(
    "legend",
    label="LEGEND\n\n"
          "  [blue box]  Framework Components (cFE, OSAL, PSP)\n"
          "  [green box] Lab Applications (ci_lab, to_lab, sch_lab)\n"
          "  [orange box] Tools (GroundSystem, elf2cfetbl, tblCRCTool)\n"
          "  [dashed]    Testing Infrastructure\n"
          "  [ellipse]   CI/CD Workflows",
    shape="note",
    fillcolor="#FAFAFA",
    style="filled,rounded",
    penwidth="1.0",
    fontsize="9",
)

# =========================
# CONNECTORS: Bundle -> Submodules
# =========================
add_edge(graph, bundle_node, cfe_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, osal_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, psp_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, ci_lab_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, to_lab_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, sch_lab_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, sample_app_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, ground_system_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, elf2cfetbl_node, "submodule pin", color="#1F4E79")
add_edge(graph, bundle_node, tblcrctool_node, "submodule pin", color="#1F4E79")

# =========================
# FRAMEWORK LAYER CONNECTIONS
# =========================
add_edge(graph, osal_node, cfe_node, "provides primitives")
add_edge(graph, psp_node, osal_node, "hardware/OS support")
add_edge(graph, cfe_node, ci_lab_node, "hosts app", style="-")
add_edge(graph, cfe_node, to_lab_node, "hosts app", style="-")
add_edge(graph, cfe_node, sch_lab_node, "hosts app", style="-")
add_edge(graph, cfe_node, sample_app_node, "hosts app", style="-")

# Lab applications <-> cFE
add_edge(graph, ci_lab_node, cfe_node, "command ingest")
add_edge(graph, to_lab_node, cfe_node, "telemetry output")
add_edge(graph, sch_lab_node, cfe_node, "scheduler integration")

# Tools <-> Framework
add_edge(graph, elf2cfetbl_node, cfe_node, "build-time conversion", color="#555555", style="dashed")
add_edge(graph, tblcrctool_node, cfe_node, "table CRC validation", color="#555555", style="dashed")
add_edge(graph, ground_system_node, cfe_node, "telemetry & commands", color="#555555", style="dashed")

# =========================
# TESTING CONNECTIONS
# =========================
add_edge(graph, cfe_node, native_test_node, "exercised by", style="-")
add_edge(graph, cfe_node, rtems_test_node, "cross-compiled & tested", style="-")
add_edge(graph, cfe_node, startup_test_node, "verified via", style="-")
add_edge(graph, native_test_node, startup_test_node, "startup check", style="-")
add_edge(graph, rtems_test_node, startup_test_node, "startup check", style="-")

# External dependency note
qemu_note = graph.node(
    "qemu_note",
    label="External dependency:\nqemu-rtems container\n(GHCR.io/core-flight-system)",
    shape="cylinder",
    fillcolor="#FFEBEE",
    style="filled",
    color="#B71C1C",
    fontsize="8",
)
add_edge(graph, rtems_test_node, qemu_note, "uses", color="#B71C1C", style="dashed")

# =========================
# BUILD SYSTEM CONNECTIONS
# =========================
add_edge(graph, build_system_node, cfe_node, "builds", color="#6D4C41")
add_edge(graph, build_system_node, native_test_node, "produces test binaries", color="#6D4C41", style="-")
add_edge(graph, bundle_node, build_system_node, "feeds", color="#6D4C41")

# =========================
# CI/CD WORKFLOW CONNECTIONS
# =========================
add_edge(graph, wf_build, cfe_node, "verifies", color="#BF360C")
add_edge(graph, wf_rtems, rtems_test_node, "runs", color="#BF360C")
add_edge(graph, wf_deprecated, cfe_node, "deprecated variant", color="#BF360C", style="dashed")
add_edge(graph, wf_analysis, cfe_node, "static analysis", color="#BF360C", style="-")
add_edge(graph, wf_format, bundle_node, "validates", color="#BF360C", style="-")
add_edge(graph, wf_docs, bundle_node, "builds docs", color="#BF360C", style="-")
add_edge(graph, wf_coverage, native_test_node, "enforces", color="#BF360C", style="-")
add_edge(graph, wf_build, wf_coverage, "shares rules")
add_edge(graph, common_make_node, wf_build, "reused by", color="#FF6F00", style="-")
add_edge(graph, common_make_node, wf_rtems, "reused by", color="#FF6F00", style="-")
add_edge(graph, ccb_node, bundle_node, "aggregates PRs", color="#FF6F00", style="-")

# =========================
# ARCHITECTURAL CONCEPTS
# =========================
add_edge(graph, bundle_node, version_pin_node, "defines", color="#1565C0")
add_edge(graph, bundle_node, integration_node, "provides", color="#1565C0")
add_edge(graph, version_pin_node, cfe_node, "pins versions", color="#1565C0", style="-")

# =========================
# LAYOUT: rank groups for visual layers
# =========================
# Use subgraph-ish grouping via invisible nodes to organize layers
layer_nodes = [
    "osal_layer": "Framework Layer",
    "lab_layer": "Applications",
    "tools_layer": "Tools",
    "test_layer": "Testing",
    "ci_layer": "CI/CD",
    "meta_layer": "Meta-Repository",
]

# Add invisible grouping nodes with rank constraints
for name, label in layer_nodes:
    graph.node(name, label=label, shape=None, style="invis")

# Set edge constraints for ordering
graph.edge("meta_layer", bundle_node, style="invis")
graph.edge("bundle_node", "osal_layer", style="invis")
graph.edge("osal_layer", "lab_layer", style="invis")
graph.edge("lab_layer", "tools_layer", style="invis")
graph.edge("tools_layer", "test_layer", style="invis")
graph.edge("test_layer", "ci_layer", style="invis")

# Render the diagram
graph.render(filename="cFS_Bundle_Architecture", cleanup=True)
print("Diagram generated: cFS_Bundle_Architecture.png")