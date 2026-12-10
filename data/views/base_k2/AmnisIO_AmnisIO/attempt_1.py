from graphviz import Digraph

graph = Digraph(
    name="AmnisIO_Architecture",
    description="AmnisIO toolchain: reactive TypeScript programs transpiled to C for embedded platforms",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white"},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica"},
)

# --- Layers ---
# Developer/Client layer
dev = graph.node(
    "Developer",
    "Developer\n(TypeScript Program)",
    shape="box",
    style="rounded,filled",
    fillcolor="#D6EAF8",
    color="#2E86C1",
    fontsize="12",
)

# Core FRP library layer
rivulet = graph.node(
    "RIVULET",
    "FRP Stream Library\n@amnisio/rivulet\nperiodic • sample • map • fold",
    shape="box",
    style="rounded,filled",
    fillcolor="#D5F5E3",
    color="#1E8449",
    fontsize="11",
)

# Board abstraction layer
board_layers = [
    graph.node(
        "BOARD_ABSTR",
        "Board Abstraction Layer\n(@amnisio/arduino-uno)\nSources (inputs) → Sinks (outputs)",
        shape="box",
        style="rounded,filled",
        fillcolor="#FCF3CF",
        color="#B7950B",
        fontsize="11",
    ),
    graph.node(
        "GYRUS",
        "gyrus C Libraries\n(embedded stream runtime)",
        shape="box",
        style="rounded,filled",
        fillcolor="#FADBD8",
        color="#C0392B",
        fontsize="11",
    ),
]

# Build toolchain layer
typewriter = graph.node(
    "TYPEWRITER",
    "typewriter\nTypeScript → C\nTranspiler",
    shape="box",
    style="rounded,filled",
    fillcolor="#E8DAEF",
    color="#7D3C98",
    fontsize="11",
)

platformio = graph.node(
    "PLATFORMIO",
    "PlatformIO\nCompiler / Builder",
    shape="box",
    style="rounded,filled",
    fillcolor="#E8DAEF",
    color="#7D3C98",
    fontsize="11",
)

# Deployment layer
arduino = graph.node(
    "ARDUINO",
    "Arduino Uno\nEmbedded Device",
    shape="box",
    style="rounded,filled",
    fillcolor="#FADBD8",
    color="#922B21",
    fontsize="12",
)

# CLI layer
cli = graph.node(
    "CLI",
    "CLI Orchestrator\nbin/index.js\ninit • build • clean • deploy",
    shape="box",
    style="rounded,filled",
    fillcolor="#D5F5E3",
    color="#1E8449",
    fontsize="11",
)

# --- Connectors ---
graph.edge(dev, rivulet, label="imports", color="#2E86C1", style="solid", arrowhead="vee")
graph.edge(dev, board_layers[0], label="uses", color="#B7950B", style="solid", arrowhead="vee")

graph.edge(cli, typewriter, label="runs", color="#7D3C98", style="dashed", arrowhead="vee")
graph.edge(typewriter, platformio, label="feeds", color="#7D3C98", style="solid", arrowhead="vee")
graph.edge(platformio, arduino, label="deploys to", color="#7D3C98", style="dashed", arrowhead="vee")

graph.edge(rivulet, board_layers[0], label="adapter", color="#B7950B", style="dashed", arrowhead="vee")
graph.edge(board_layers[0], gyrus, label="transpiles to", color="#C0392B", style="solid", arrowhead="vee")

# --- Design patterns annotation ---
patterns = graph.node(
    "PATTERNS",
    "Design Patterns:\nObserver/Subscription\nFactory (createSinks)\nCommand (CLI subcommands)\nAdapter (Sources/Sinks)",
    shape="note",
    style="filled",
    fillcolor="#FEF9E7",
    color="#9A7D0A",
    fontsize="10",
)

# --- Security annotation ---
security = graph.node(
    "SECURITY",
    "Security Note:\nShell injection risk in\nbin/index.js — user\ninput concatenated into\nshell commands unsanitized",
    shape="warning",
    style="filled",
    fillcolor="#FDEDEC",
    color="#922B21",
    fontsize="10",
)

# --- Legend ---
legend = graph.node(
    "LEGEND",
    "Legend:\n[◀──] data flow (solid)\n[- - -] control/command flow (dashed)\n[note] design patterns\n[warning] security concern",
    shape="component",
    style="filled",
    fillcolor="#F4F6F6",
    color="#566573",
    fontsize="10",
)

# Layout: Developer -> FRP -> CLI -> typewriter -> PlatformIO -> Arduino
# Board abstraction bridges FRP and gyrus runtime
graph.render("amnisio_architecture", cleanup=True)