from diagrams import Cloud, Box, Flow, Flowchart, Graph
from diagrams.generic.generic import Generic
from diagrams.programming.flowchart import Process, InputOutput, Decision, Loop

# Define nodes based on the summary and metadata
# Core Framework Components (Data Structures & Macros)
macros = Box("Macros.h", fillcolor="#f0f0f0", style="filled", note="Constants, IDs, Units")
data_structs = Box("Event.c/h, CpuList.c/h", fillcolor="#e0e0e0", style="filled", note="Event struct, CPU lists")
core_parser = Box("Reader.c/h", fillcolor="#d4e6f1", style="filled", note="Generic parsing loop, event registration")
core_handler = Box("EventHandler.c/h", fillcolor="#d4f1e6", style="filled", note="Callbacks: init, process, finalize")
supervisor = Box("Xentrace-analysis.c", fillcolor="#f0d4d4", style="filled", note="Dual-process supervisor, fork child processes")

# Analysis Examples (Plugged-in Handlers)
io_analysis = Box("blk_io_queues", fillcolor="#f8c8c8", style="filled", note="Queue lifecycle, block/unblock, interrupt waits")
cpu_time_sharing = Box("cpu_time_sharing", fillcolor="#c8f8c8", style="filled", note="CPU time, VCPU/Domain distinctions")
sched_latency = Box("cpu_wait", fillcolor="#c8f8c8", style="filled", note="Scheduling latency, wait time, micro-observing")
xen_dom_time = Box("xen_dom_time_sharing", fillcolor="#f8f8c8", style="filled", note="Time in hypervisor kernel")
xen_stats = Box("xen_stats", fillcolor="#c8c8f8", style="filled", note="Exceptions, interrupts, hypercalls")

# Architectural Patterns & Concepts
reader_handler = Box("Reader-Handler Pattern", fillcolor="#ffe0b2", style="filled", note="Decoupled parsing/analysis logic")
fsm = Box("Finite State Machine", fillcolor="#b2ebf2", style="filled", note="State transitions, accumulation logic")
lossy_data = Box("Lossy Data Handler", fillcolor="#ffb74d", style="filled", note="Detect and reset on log lag")

# Build & Docs
build = Box("Makefiles", fillcolor="#eceff1", style="filled", note="Modular build, shared objects")
docs = Box("doc/", fillcolor="#f5f5f5", style="filled", note="Mathematical definitions, design outlines")

# Create graph
g = Graph("Nikmis Xentrace-Analysis Toolkit Architecture", dir="./output", rankdir="TB")

# Add nodes
g += macros
g += data_structs
g += core_parser
g += core_handler
g += supervisor
g += io_analysis
g += cpu_time_sharing
g += sched_latency
g += xen_dom_time
g += xen_stats
g += reader_handler
g += fsm
g += lossy_data
g += build
g += docs

# Connect Core Framework to Analysis Examples (Dependency)
# All analysis modules depend on the core framework
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> core_parser
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> core_handler
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> data_structs
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> macros

# Connect Supervisor to Core Framework (Orchestration)
g += supervisor >> core_parser
g += supervisor >> core_handler
g += supervisor >> data_structs
g += supervisor >> macros

# Connect Patterns to Components
# Reader-Handler Pattern
g += reader_handler >> core_parser
g += reader_handler >> core_handler

# Finite State Machine (FSM) applied to analysis tools
g += fsm >> io_analysis
g += fsm >> cpu_time_sharing
g += fsm >> sched_latency
g += fsm >> xen_dom_time
g += fsm >> xen_stats

# Lossy Data Handling (Reset logic)
g += lossy_data >> (core_parser + core_handler)

# Build System (Dependency on all)
g += build >> supervisor
g += build >> (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats)
g += build >> (core_parser + core_handler)

# Documentation (Dependency on core)
g += docs >> core_parser
g += docs >> (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats)

# Add input/output for the supervisor (command line args)
input_node = InputOutput("Command-Line Flags (e.g., --cpu-util, --blk)", fillcolor="#f0f0f0")
output_node = InputOutput("Analysis Reports & Stats", fillcolor="#f0f0f0")

g += input_node >> supervisor
g += supervisor >> output_node

# Save graph
g.render(filename="nikmis_xentrace_architecture")