from graphviz import Digraph

# Initialize the digraph with a directed layout suitable for architectural views
dot = Digraph('AmnisIO_Architecture')
dot.attr(rankdir='TB', size='8,8')
dot.attr('node', shape='box', style='filled', fontname='Arial', fontsize=12)
dot.attr('edge', fontname='Arial', fontsize=10, penwidth=2)

# Define subgraphs to represent architectural layers
cli_layer = dot.subgraph('cli_layer')
runtime_layer = dot.subgraph('runtime_layer')
framework_layer = dot.subgraph('framework_layer')
dev_experiences = dot.subgraph('dev_experiences')

# Define components in the CLI Layer
cli_entry = DotNode("bin/index.js", label="CLI Entry Point\n(bin/index.js)\nOrchestrates Lifecycle", shape='box', fillcolor='#4CAF50')
cli_init = DotNode("init", label="init Command\nProvisioning & Setup", shape='box', fillcolor='#8BC34A')
cli_build = DotNode("build", label="build Command\nTranspilation & Compilation", shape='box', fillcolor='#8BC34A')
cli_deploy = DotNode("deploy", label="deploy Command\nBinary Upload", shape='box', fillcolor='#8BC34A')
cli_clean = DotNode("clean", label="clean Command\nCleanup Artifacts", shape='box', fillcolor='#8BC34A')

cli_layer.add_node(cli_entry)
cli_layer.add_node(cli_init)
cli_layer.add_node(cli_build)
cli_layer.add_node(cli_deploy)
cli_layer.add_node(cli_clean)

# Define components in the Runtime Layer
arduino_board = DotNode("Arduino Uno", label="Arduino Uno\n(Microcontroller)", shape='box', fillcolor='#FFC107')
platformio = DotNode("PlatformIO", label="PlatformIO\n(Build Environment)", shape='box', fillcolor='#FF9800')
rivulet_lib = DotNode("@amnisio/rivulet", label="@amnisio/rivulet\n(Stream Operations)", shape='box', fillcolor='#FF5722')
gyrus_lib = DotNode("gyrus", label="gyrus\n(C Source Library)", shape='box', fillcolor='#FF5722')

runtime_layer.add_node(arduino_board)
runtime_layer.add_node(platformio)
runtime_layer.add_node(rivulet_lib)
runtime_layer.add_node(gyrus_lib)

# Define components in the Framework Layer
transpiler = DotNode("typewriter", label="typewriter\n(Transpiler)", shape='box', fillcolor='#9C27B0')
config_layer = DotNode(".amnisio.config.json", label=".amnisio.config.json\n(Config File)", shape='box', fillcolor='#9C27B0')
board_config = DotNode("configs/arduino-uno.ts", label="configs/arduino-uno.ts\n(Board Config)", shape='box', fillcolor='#9C27B0')
types_def = DotNode("configs/types.ts", label="configs/types.ts\n(Type Definitions)", shape='box', fillcolor='#9C27B0')

framework_layer.add_node(transpiler)
framework_layer.add_node(config_layer)
framework_layer.add_node(board_config)
framework_layer.add_node(types_def)

# Define components in Developer Experience
examples_dir = DotNode("examples/", label="examples/\n(Demo Modules)", shape='box', fillcolor='#00BCD4')
blink_example = DotNode("blink.ts", label="blink.ts\n(Basic Interaction)", shape='box', fillcolor='#0097A7')
signal_example = DotNode("Signal Processing", label="Signal Processing\n(PWM Fading, Async)", shape='box', fillcolor='#0097A7')

dev_experiences.add_node(examples_dir)
dev_experiences.add_node(blink_example)
dev_experiences.add_node(signal_example)

# Add edges to represent connections and data flow
# CLI Layer connections
dot.edge(cli_entry, cli_init, label='init')
dot.edge(cli_entry, cli_build, label='build')
dot.edge(cli_entry, cli_deploy, label='deploy')
dot.edge(cli_entry, cli_clean, label='clean')

# CLI to Framework connections
dot.edge(cli_init, config_layer, label='reads config')
dot.edge(cli_build, transpiler, label='invokes transpiler')
dot.edge(cli_deploy, platformio, label='delegates to PI')

# Framework to Runtime connections
dot.edge(transpiler, rivulet_lib, label='generates C code')
dot.edge(board_config, rivulet_lib, label='defines dependencies')
dot.edge(types_def, board_config, label='interfaces')
dot.edge(config_layer, board_config, label='specifies board')

# Runtime Layer connections
dot.edge(arduino_board, rivulet_lib, label='consumes streams')
dot.edge(arduino_board, gyrus_lib, label='exposes hardware')
dot.edge(rivulet_lib, gyrus_lib, label='relies on')
dot.edge(platformio, gyrus_lib, label='compiles C code')

# Developer Experience connections
dot.edge(examples_dir, blink_example, label='contains')
dot.edge(examples_dir, signal_example, label='demonstrates')
dot.edge(blink_example, rivulet_lib, label='utilizes operators')
dot.edge(signal_example, rivulet_lib, label='utilizes operators')

# Add legend
legend = DotNode("Legend", label="Legend", shape='box', fillcolor='white')
legend.add_node(cli_entry)
legend.add_node(arduino_board)
legend.add_node(transpiler)
legend.add_node(examples_dir)

dot.render('amnisio_arch', view=True)