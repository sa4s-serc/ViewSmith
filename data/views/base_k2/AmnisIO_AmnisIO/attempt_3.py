from graphviz import Digraph

graph = Digraph(
    name="AmnisIO_Architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white", "splines": "spline", "nodesep": 0.6, "ranksep": 0.8},
    node_attr={"shape": "box", "style": "rounded,filled", "fontname": "Helvetica", "fontsize": "12"},
    edge_attr={"fontname": "Helvetica", "fontsize": "10"},
)

# --- Developer layer ---
dev = graph.node(
    "Developer",
    "Developer\n(TypeScript Program)",
    shape="box",
    style="rounded,filled",
    fillcolor="#D6EAF8",
    color="#2E86C1",
    fontsize="12",
)

# --- Core FRP library ---
rivulet = graph.node(
    "RIVULET",
    "FRP Stream Library\n@amnisio/rivulet\nperiodic \u2022 sample \u2022 map \u2022 fold",
    shape="box",
    style="rounded,filled",
    fillcolor="#D5F5E3",
    color="#1E8449",
    fontsize="11",
)

# --- Board abstraction layer ---
board = graph.node(
    "BOARD_ABSTR",
    "Board Abstraction Layer\n(@amnisio/arduino-uno)\nSources (inputs) \u2192 Sinks (outputs)",
    shape="box",
    style="rounded,filled",
    fillcolor="#FCF3CF",
    color="#B7950B",
    fontsize="11",
)

# --- Transpiled runtime ---
gyrus = graph.node(
    "GYRUS",
    "gyrus C Libraries\n(embedded stream runtime)",
    shape="box",
    style="rounded,filled",
    fillcolor="#FADBD8",
    color="#C0392B",
    fontsize="11",
)

# --- CLI orchestrator ---
cli = graph.node(
    "CLI",
    "CLI Orchestrator\nbin/index.js\ninit \u2022 build \u2022 clean \u2022 deploy",
    shape="box",
    style="rounded,filled",
    fillcolor="#D5F5E3",
    color="#1E8449",
    fontsize="11",
)

# --- Transpiler ---
typewriter = graph.node(
    "TYPEWRITER",
    "typewriter\nTypeScript \u2192 C\nTranspiler",
    shape="box",
    style="rounded,filled",
    fillcolor="#E8DAEF",
    color="#7D3C98",
    fontsize="11",
)

# --- Build system ---
platformio = graph.node(
    "PLATFORMIO",
    "PlatformIO\nCompiler / Builder",
    shape="box",
    style="rounded,filled",
    fillcolor="#E8DAEF",
    color="#7D3C98",
    fontsize="11",
)

# --- Target device ---
arduino = graph.node(
    "ARDUINO",
    "Arduino Uno\nEmbedded Device",
    shape="box",
    style="rounded,filled",
    fillcolor="#FADBD8",
    color="#922B21",
    fontsize="12",
)

# --- Examples ---
examples = graph.node(
    "EXAMPLES",
    "Examples\nexamples/arduino-uno/*.ts\n(6 programs: blink, button, PWM, pull-up, multi-LED)",
    shape="note",
    style="filled",
    fillcolor="#FEF9E7",
    color="#9A7D0A",
    fontsize="10",
)

# --- Config layer ---
configs = graph.node(
    "CONFIG",
    "Configuration Layer\nconfigs/index.ts \u2022 types.ts\nBoard configs: PlatformIO\ndeps, C lib URLs",
    shape="note",
    style="filled",
    fillcolor="#FEF9E7",
    color="#9A7D0A",
    fontsize="10",
)

# --- Security annotation ---
security = graph.node(
    "SECURITY",
    "Security Note:\nShell injection risk in\nbin/index.js \u2014 user\ninput concatenated into\nshell commands unsanitized",
    shape="warning",
    style="filled",
    fillcolor="#FDEDEC",
    color="#922B21",
    fontsize="10",
)

# --- Legend ---
legend = graph.node(
    "LEGEND",
    "Legend:\n[solid] data flow\n[dashed] control/command flow\n[note] supporting layer\n[warning] security concern",
    shape="component",
    style="filled",
    fillcolor="#F4F6F6",
    color="#566573",
    fontsize="10",
)

# --- Connectors: developer -> FRP -> board abstraction ---
graph.edge(dev, rivulet, label="imports", color="#2E86C1", style="solid", arrowhead="vee")
graph.edge(rivulet, board, label="adapts via Sources/Sinks", color="#B7950B", style="dashed", arrowhead="vee")
graph.edge(dev, board, label="uses", color="#2E86C1", style="solid", arrowhead="vee")

# --- Connectors: FRP library -> runtime (via board abstraction) ---
graph.edge(board, gyrus, label="transpiles to (C)", color="#C0392B", style="solid", arrowhead="vee")

# --- Connectors: CLI pipeline ---
graph.edge(cli, typewriter, label="runs", color="#7D3C98", style="dashed", arrowhead="vee")
graph.edge(typewriter, platformio, label="feeds", color="#7D3C98", style="solid", arrowhead="vee")
graph.edge(platformio, arduino, label="deploys to", color="#7D3C98", style="dashed", arrowhead="vee")

# --- Connectors: examples and config to CLI ---
graph.edge(examples, cli, label="drives", color="#9A7D0A", style="dashed", arrowhead="vee")
graph.edge(configs, cli, label="configures", color="#9A7D0A", style="dashed", arrowhead="vee")

# --- Annotations: patterns and security ---
graph.edge(dev, security, label="concerns", color="#922B21", style="dashed", arrowhead="vee")
graph.edge(cli, security, label="risk", color="#922B21", style="dashed", arrowhead="vee")

# --- Render ---
graph.render("amnisio_architecture", cleanup=True)