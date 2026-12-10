from diagrams import Cloud, Box, Flow, Flowchart, Graph
from diagrams.generic.generic import Generic

# Define nodes based on the summary and metadata
# Core Framework components
reader = Box("Reader", fillcolor="#ffcccc", style="filled", note="Parser loop, event registration")
handler = Box("Handler", fillcolor="#ccffcc", style="filled", note="Callbacks: init, process_event, finalize")
event_struct = Box("Event", fillcolor="#eeeeee", note="Metadata, CPU ID, timestamps, payloads")

# Core Framework (include/src)
core_parser = Box("Reader.c/h", fillcolor="#ddd", style="filled")
core_handler = Box("EventHandler.c/h", fillcolor="#ddd", style="filled")
core_data = Box("Event.c/h, CpuList.c/h", fillcolor="#ddd", style="filled")
macros = Box("Macros.h", fillcolor="#ddd", style="filled")
entry = Box("Xentrace-analysis.c", fillcolor="#ddd", style="filled", note="Main launcher, dual-process fork")

# Analysis Examples (examples/)
io_analysis = Box("blk_io_queues/", fillcolor="#ff9999", style="filled", note="Queue lifecycle, block/unblock")
cpu_analysis = Box("cpu_time_sharing/", fillcolor="#99ff99", style="filled", note="CPU time, sched latency")
hypervisor_analysis = Box("xen_dom_time_sharing/", fillcolor="#ffff99", style="filled", note="Time in hypervisor")
stats_analysis = Box("xen_stats/", fillcolor="#9999ff", style="filled", note="Exceptions, interrupts")

# Patterns
plugin_arch = Box("Plugin Architecture", fillcolor="#ffcccc", style="filled", note="Reader-Handler separation")
fsm = Box("Finite State Machine", fillcolor="#ccffcc", style="filled", note="State transitions, accumulation logic")
lossy_data = Box("Lossy Data Handler", fillcolor="#ffcccc", style="filled", note="Reset counters on data loss")

# Build System
build = Box("Makefiles", fillcolor="#dddddd", style="filled", note="Modular build, shared objects")
docs = Box("doc/", fillcolor="#eeeeee", style="filled", note="Mathematical definitions, design outlines")

# Create graph
g = Graph("Nikmis Xentrace-Analysis Toolkit Architecture", dir="./output")

# Add nodes
g += reader
g += handler
g += event_struct
g += core_parser
g += core_handler
g += core_data
g += macros
g += entry
g += io_analysis
g += cpu_analysis
g += hypervisor_analysis
g += stats_analysis
g += plugin_arch
g += fsm
g += lossy_data
g += build
g += docs

# Connect core framework to analysis examples
g += reader >> core_parser
g += core_handler >> core_handler
g += core_data >> core_data
g += macros >> macros
g += entry >> (core_parser + core_handler)

# Connect analysis examples to core framework
g += io_analysis >> core_parser
g += cpu_analysis >> core_parser
g += hypervisor_analysis >> core_parser
g += stats_analysis >> core_parser

# Connect patterns to specific components
g += plugin_arch >> (handler + reader)
g += fsm >> (io_analysis + cpu_analysis + hypervisor_analysis)
g += lossy_data >> core_handler

# Connect build and docs
g += build >> core_parser
g += build >> (io_analysis + cpu_analysis + hypervisor_analysis + stats_analysis)
g += docs >> core_parser
g += docs >> io_analysis

# Style adjustments
g.node(entry, label="Supervisor Process", fillcolor="#ff9999")
g.node(reader, label="Generic Reader", fillcolor="#99ccff")
g.node(handler, label="Handler Interface", fillcolor="#99ccff")
g.node(core_parser, label="Parsing Core", fillcolor="#cccccc")
g.node(core_handler, label="EventHandler", fillcolor="#cccccc")
g.node(io_analysis, label="I/O Analysis", fillcolor="#ff9999")
g.node(cpu_analysis, label="CPU Analysis", fillcolor="#99ff99")
g.node(hypervisor_analysis, label="Hypervisor Analysis", fillcolor="#ffff99")
g.node(stats_analysis, label="Stats Analysis", fillcolor="#9999ff")

# Save graph
g.render(filename="nikmis_xentrace_architecture")