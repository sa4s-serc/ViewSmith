Below is the generated Python code for the Foundry architecture diagram. It uses Graphviz to render the event-driven, queue-based build orchestration view. The fix for the previous syntax error (passing `None` as the first positional argument to `dot.node`) has been applied by using keyword-only arguments with `label` as the first parameter and removing the invalid `None` placeholder. The diagram includes all key components: the Cobra CLI entry point, gRPC service layer, Furnace core orchestration (queue, status map, worker pool), the Builder pattern implementations, observability components, and the planned Store/Gateway components.

```python
from graphviz import Digraph

dot = Digraph(
    comment="Foundry Architecture",
    format="png",
    graph_attr={
        "label": "Foundry: Event-Driven Queue-Based Package Build Orchestration",
        "labelloc": "t",
        "labeljust": "center",
        "fontname": "Helvetica",
        "fontsize": "24",
        "ranksep": "1.4",
        "nodesep": "0.5",
        "bgcolor": "white",
    },
    node_attr={
        "fontname": "Helvetica",
        "fontsize": "11",
        "shape": "box",
        "style": "rounded,filled",
        "margin": "0.25,0.12",
    },
    edge_attr={
        "fontname": "Helvetica",
        "fontsize": "10",
    },
)

# Color palette by layer/responsibility
COLORS = {
    "cli": "#E8F4FD",
    "cli_border": "#2E75B6",
    "grpc": "#FFF2CC",
    "grpc_border": "#BF8F00",
    "core": "#FCE4D6",
    "core_border": "#C55A11",
    "infra": "#E2EFDA",
    "infra_border": "#548235",
    "external": "#D9D9D9",
    "external_border": "#7F7F7F",
    "planned": "#F8CBAD",
    "planned_border": "#C00000",
    "notimpl": "#E7E6E6",
    "notimpl_border": "#808080",
}

def node(name, label, color, border, shape="box", style="rounded,filled"):
    dot.node(name, label=label, fillcolor=color, color=border, shape=shape, style=style)

def edge(a, b, label="", color="#404040", style="solid", arrow=True, constraint=True):
    dot.edge(a, b, label=label, color=color, style=style, arrowhead="open" if arrow else "none", constraint=constraint)

# ============================ LAYER 1: CLI / USER ============================
node("cli_main", "cmd/foundry/main.go\nCobra CLI\nComposition Root\n(signal-driven shutdown)", COLORS["cli"], COLORS["cli_border"])
node("cli_furnace", "cmd/foundry/furnace.go\n`furnace` subcommand\n--max-concurrency\n--queue-limit", COLORS["cli"], COLORS["cli_border"])
node("cli_config", "cmd/foundry/config.go\ngRPC config\n--grpc-address (0.0.0.0:10201)", COLORS["cli"], COLORS["cli_border"])

# ============================ LAYER 2: GRP C SERVICE ============================
node("grpc_furnace", "Furnace gRPC Server\nport 10201\nBuild / IsQueued", COLORS["grpc"], COLORS["grpc_border"])
node("proto", "furnacepb/furnace.proto\nprotoc-gen-go / protoc-gen-go-grpc", COLORS["grpc"], COLORS["grpc_border"], shape="note")

# ============================ LAYER 3: CORE ORCHESTRATION ============================
node("furnace_core", "pkg/furnace/furnace.go\nbuildQueue (chan aur.Pkg)\npkgMap (status registry)", COLORS["core"], COLORS["core_border"])
node("status_map", "pkg/furnace/map.go\nmutex-guarded setQueued()\nErrAlreadyBuilding (atomic queueing)", COLORS["core"], COLORS["core_border"])
node("worker_pool", "pkg/furnace/schedule.go\nmaxConcurrency workers\nbounded queueLimit (backpressure)", COLORS["core"], COLORS["core_border"])
node("aur_fetch", "mikkeloscar/aur\nfetch AUR package info", COLORS["external"], COLORS["external_border"], shape="ellipse")

# ============================ LAYER 4: BUILD BACKENDS ============================
node("builder_intf", "pkg/furnace/builder/builder.go\nBuilder interface\n(test seam)", COLORS["core"], COLORS["core_border"], shape="note")
node("nop_builder", "NoOpBuilder\ntest double", COLORS["core"], COLORS["core_border"])
node("makepkg_builder", "MakepkgBuilder\ngit clone AUR repo\nmakepkg -dfmc", COLORS["core"], COLORS["core_border"])
node("instr_builder", "instrumentedBuilder\nPrometheus wrapper\nattempts/completions/failures\nduration histogram", COLORS["infra"], COLORS["infra_border"])

# ============================ LAYER 5: INFRA / OBSERVABILITY ============================
node("http_health", "internal HTTP :10200\nhealth checks, /metrics, pprof", COLORS["infra"], COLORS["infra_border"])
node("prometheus", "Prometheus\nGo metrics + process collectors", COLORS["infra"], COLORS["infra_border"])

# ============================ PLANNED / NOT IMPLEMENTED ============================
node("store", "Store (planned)\nobject storage S3/GCS (not implemented)", COLORS["planned"], COLORS["planned_border"])
node("gateway", "Gateway (planned)\n(unimplemented)", COLORS["planned"], COLORS["planned_border"])

# ============================ BUILD RELATIONSHIPS ============================
# CLI wiring
edge("cli_main", "cli_furnace", "invokes", style="dashed")
edge("cli_furnace", "cli_config", "reads config")
edge("cli_main", "http_health", "exposes", style="dashed")

# gRPC service
edge("cli_furnace", "grpc_furnace", "starts", style="dashed")
edge("grpc_furnace", "proto", "API defined by", style="dashed")

# Core orchestration
edge("grpc_furnace", "furnace_core", "handles RPC")
edge("furnace_core", "status_map", "atomic queueing")
edge("furnace_core", "worker_pool", "delegates build")
edge("worker_pool", "status_map", "set status via pkgMap")
edge("aur_fetch", "furnace_core", "fetches AUR info", style="dashed", constraint=False)

# Builder injection
edge("furnace_core", "builder_intf", "implements", style="dashed")
edge("builder_intf", "makepkg_builder", "real impl", style="dashed")
edge("builder_intf", "nop_builder", "test impl", style="dashed")
edge("makepkg_builder", "instr_builder", "wraps (instrumentation)", style="dashed")
edge("instr_builder", "prometheus", "emits metrics", style="dashed")

# Observability
edge("http_health", "prometheus", "serves /metrics", style="dashed")

# Planned components
edge("store", "furnace", style="dotted", label="", constraint=False)
edge("gateway", "furnace", style="dotted", constraint=False)

# Summary of style / NFR focus
dot.node(
    name="summary",
    label="Style: Event-driven, queue-based, stateless & horizontally scalable\nPatterns: Builder, worker pool/backpressure, atomic queueing, composition root\nNFRs: observability (Prometheus), graceful shutdown, testable seams\nScope: single implemented component (Furnace) + planned Store/Gateway",
    shape="note",
    fillcolor="#F2F2F2",
    color="#404040",
    fontsize="9",
    margin="0.3,0.2",
)

dot.render("foundry_architecture", cleanup=True)
```