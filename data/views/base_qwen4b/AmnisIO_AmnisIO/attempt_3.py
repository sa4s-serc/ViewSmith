from diagrams import Cluster, Cloud, Box
from diagrams.aws.general import Client
from diagrams.programming.flowchart import StartEnd
from diagrams.programming.framework import NodeJS
from diagrams.programming.language import TypeScript, C
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Python
from diagrams.programming.framework import Docker
from diagrams.onprem.iac import PlatformIO
from diagrams.aws.iot import InternetOfThings
from diagrams.onprem.vcs import Git
from diagrams.programming.framework import Angular
from diagrams.programming.flowchart import Decision
from diagrams.programming.flowchart import LoopLimit
from diagrams.programming.flowchart import Merge

# Define the main diagram
dot = Diagram("AmnisIO Architecture View", comment="High-level reactive IoT framework for microcontrollers")

# Create a root cluster for the main application structure
main_app = Cluster("Application Layer")

# Node representing the CLI Entry Point
cli_entry = Box("CLI Entry Point\n(bin/index.js)")
cli_entry.attr(shape="box", color="lightgreen", fontcolor="black")

# Node representing the Configuration Layer
config_layer = Box(".amnisio.config.json\nBoard & Dependency Config")
config_layer.attr(shape="box", color="lightblue", fontcolor="black")

# Node representing the Configs Module
configs_module = Box("configs/\n(arduino-uno.ts, types.ts)")
configs_module.attr(shape="box", color="lightyellow", fontcolor="black")

# Node representing the Examples
examples_module = Box("examples/\n(Demo Modules: blink.ts, PWM Fading)")
examples_module.attr(shape="box", color="lightpink", fontcolor="black")

# Node representing the Core Framework (Transpiler & Operators)
core_framework = Box("Core Framework\n(typewriter, rivulet, gyorus)")
core_framework.attr(shape="box", color="purple", fontcolor="black")

# Node representing the Hardware abstraction
hardware_abstraction = Box("Hardware Abstraction\n(Sources: D2$, Sinks: LED$)")
hardware_abstraction.attr(shape="box", color="orange", fontcolor="black")

# Node representing the Transpiler
transpiler = Box("Transpiler\n(typewriter)\nTS -> C")
transpiler.attr(shape="box", color="red", fontcolor="black")

# Node representing the C Runtime
c_runtime = Box("C Runtime\n(PlatformIO, Arduino, rivulet C lib)")
c_runtime.attr(shape="box", color="darkblue", fontcolor="black")

# Node representing the Microcontroller
arduino_board = Box("Arduino Uno\n(Microcontroller)")
arduino_board.attr(shape="box", color="grey", fontcolor="black")

# Connect CLI to Config
main_app.add([cli_entry, config_layer, configs_module, examples_module, core_framework, hardware_abstraction, transpiler, c_runtime, arduino_board])

main_app.add_edge(cli_entry, config_layer, label="reads", dir=1)
main_app.add_edge(cli_entry, configs_module, label="uses", dir=1)
main_app.add_edge(cli_entry, core_framework, label="invokes", dir=1)
main_app.add_edge(core_framework, transpiler, label="uses", dir=1)
main_app.add_edge(transpiler, c_runtime, label="generates C", dir=1)
main_app.add_edge(configs_module, c_runtime, label="defines deps", dir=1)
main_app.add_edge(configs_module, configs_module, label="interface", dir=1)

# Connect Hardware Abstraction to Core and Runtime
main_app.add_edge(hardware_abstraction, core_framework, label="abstracts", dir=1)
main_app.add_edge(core_framework, hardware_abstraction, label="operates", dir=1)

# Connect Examples to Core
main_app.add_edge(examples_module, core_framework, label="uses", dir=1)
main_app.add_edge(examples_module, hardware_abstraction, label="utilizes", dir=1)

# Connect C Runtime to Hardware
main_app.add_edge(c_runtime, hardware_abstraction, label="drives", dir=1)
main_app.add_edge(hardware_abstraction, c_runtime, label="exposes", dir=1)

# Connect Microcontroller to Runtime
main_app.add_edge(c_runtime, arduino_board, label="compiles ->", dir=1)
main_app.add_edge(arduino_board, c_runtime, label="executes", dir=1)

# Add Cloud for external dependencies (Node/TS environment)
nodejs_env = Cloud(label="Node.js / TypeScript Environment")
nodejs_env.attr(color="lightblue", fontcolor="black")

# Connect NodeJS to CLI and Examples
nodejs_env.attr(shape="cloud", color="lightblue", fontcolor="black")
nodejs_env.add_node(NodeJS())
nodejs_env.add_node(TypeScript())
nodejs_env.add_node(Angular()) # Just to show frontend-like capability if applicable, but mainly CLI here

main_app.add_edge(nodejs_env, cli_entry, label="runs", dir=1)
main_app.add_edge(nodejs_env, examples_module, label="contains", dir=1)

# Connect Git for version control
git_repo = Box("Git Repository\n(C/TS source management)")
git_repo.attr(shape="box", color="darkgrey", fontcolor="black")

main_app.add_edge(git_repo, configs_module, label="tracks", dir=1)
main_app.add_edge(git_repo, examples_module, label="manages", dir=1)
main_app.add_edge(git_repo, nodejs_env, label="pushes", dir=1)

# Add specific IoT context
iot_context = InternetOfThings()
iot_context.attr(shape="internet_of_things", color="lightblue", fontcolor="black")

main_app.add_edge(arduino_board, iot_context, label="part of", dir=1)

# Render the diagram
dot.add(main_app, label="Architecture View")
dot.render("amnisio_view", view=True)