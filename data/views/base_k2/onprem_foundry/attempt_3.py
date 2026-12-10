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
        "ranksep": "1.6",
        "nodesep": "0.55",
        "bgcolor": "white",
        "fontcolor": "#333333",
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
        "color": "#404040",
    },
)

COLORS = {
    "cli": ("#E8F4FD", "#2E75B6"),
    "grpc": ("#FFF2CC", "#BF8F00"),
    "core": ("#FCE4D6", "#C55A11"),
    "infra": ("#E2EFDA", "#548235"),
    "external": ("#D9D9D9", "#7F7F7F"),
    "planned": ("#F8CBAD", "#C00000"),
    "summary": ("#F2F2F2", "#404040"),
}

def node(name, label, color_key="core", shape="box", style="rounded,filled"):
    fill, border = COLORS[color_key]
    dot.node(name, label=label, fillcolor=fill, color=border, shape=shape, style=style)

def edge(a, b, label="", color="#404040", style="solid", arrow=True, constraint=True):
    dot.edge(a, b, label=label, color=color, style=style, arrowhead="open" if arrow else "none", constraint=constraint)

# ============================ LAYER 1: CLI / ENTRY ============================
node("cli_main", "cmd/foundry/main.go\nCobra CLI (top-level)\nComposition Root\n(signal-driven shutdown)", "cli")
node("cli_furnace", "cmd/foundry/furnace.go\n`furnace` subcommand\n--max-concurrency\n--queue-limit", "cli")
node("cli_config", "cmd/foundry/config.go\ngRPC config\n--grpc-address (0.0.0.0:10201)", "cli")

# ============================ LAYER 2: GRP C SERVICE ============================
node("grpc_furnace", "Furnace gRPC Server\nport 10201\nRPC: Build / IsQueued", "grpc")
node("proto", "furnacepb/furnace.proto\nprotoc-gen-go / protoc-gen-go-grpc", "grpc", shape="note")

# ============================ LAYER 3: CORE ORCHESTRATION ============================
node("furnace_core", "pkg/furnace/furnace.go\nbuildQueue (chan aur.Pkg)\npkgMap (thread-safe status registry)", "core")
node("status_map", "pkg/furnace/map.go\nmutex-guarded setQueued()\nErrAlreadyBuilding = atomic queueing", "core")
node("worker_pool", "pkg/furnace/schedule.go\nmaxConcurrency workers\nbounded queueLimit = backpressure", "core")
node("aur_fetch", "mikkeloscar/aur\nfetch AUR package info", "external", shape="ellipse")

# ============================ LAYER 4: BUILD BACKENDS ============================
node("builder_intf", "pkg/furnace/builder/builder.go\nBuilder interface (test seam)", "core", shape="note")
node("nop_builder", "NoOpBuilder\ntest double", "core")
node("makepkg_builder", "MakepkgBuilder\ngit clone AUR repo\nruns: makepkg -dfmc", "core")
node("instr_builder", "instrumentedBuilder\nPrometheus wrapper\nattempts/completions/failures\nduration histogram", "infra")

# ============================ LAYER 5: INFRA / OBSERVABILITY ============================
node("http_health", "internal HTTP :10200\nhealth checks, /metrics, pprof", "infra")
node("prometheus", "Prometheus\nGo metrics + process collectors", "infra")

# ============================ PLANNED / NOT IMPLEMENTED ============================
node("store", "Store (planned)\nobject storage S3/GCS (not implemented)", "planned")
node("gateway", "Gateway (planned)\n(unimplemented)", "planned")

# ============================ BUILD RELATIONSHIPS ============================
# CLI wiring
edge("cli_main", "cli_furnace", "invokes", style="dashed")
edge("cli_furnace", "cli_config", "reads config", style="dashed")
edge("cli_main", "http_health", "exposes", style="dashed")

# gRPC service
edge("cli_furnace", "grpc_furnace", "starts", style="dashed")
edge("grpc_furnace", "proto", "API defined by", style="dashed")

# Core orchestration
edge("grpc_furnace", "furnace_core", "handles RPC")
edge("furnace_core", "status_map", "atomic queueing", style="dashed")
edge("furnace_core", "worker_pool", "delegates build")
edge("worker_pool", "status_map", "set status via pkgMap", style="dashed")
edge("aur_fetch", "furnace_core", "fetches AUR info", style="dotted", constraint=False)

# Builder pattern / dependency injection
edge("furnace_core", "builder_intf", "implements", style="dashed")
edge("builder_intf", "makepkg_builder", "real impl", style="dashed")
edge("builder_intf", "nop_builder", "test impl", style="dashed")
edge("makepkg_builder", "instr_builder", "wraps (instrumentation)", style="dashed")
edge("instr_builder", "prometheus", "emits metrics", style="dashed")

# Observability
edge("http_health", "prometheus", "serves /metrics", style="dashed")

# Planned components (future Store/Gateway)
edge("store", "furnace_core", style="dotted", constraint=False)
edge("gateway", "grpc_furnace", style="dotted", constraint=False)

# ============================ STYLE / NFR SUMMARY ============================
node("summary", "Style: event-driven, queue-based, stateless & horizontally scalable\nPatterns: Builder, worker pool/backpressure, atomic queueing, composition root\nNFRs: observability (Prometheus), graceful shutdown, testable seams\nScope: single implemented component (Furnace) + planned Store/Gateway", "summary", shape="note")

dot.render("foundry_architecture", cleanup=True)