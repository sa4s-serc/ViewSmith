from diagrams import Cloud, Box, Label, Note, Process, Actor, Internet, Server, Database, Router, Switch, Network, EdgeStyle
from diagrams.network import Network as Net
from diagrams.onprem.network import Nginx, Apache
from diagrams.onprem.queue import Kafka
from diagrams.onprem.database import Cassandra, MongoDB
from diagrams.onprem.monitoring import Prometheus, Grafana
from diagrams.programming import Flowchart
from diagrams.programming.flowchart import Process as FlowProcess, InputOutput as FlowInputOutput, Decision as FlowDecision
from diagrams.generic import Generic
import diagrams

# Define the diagram
g = diagrams.Flowchart("Nikmis Xentrace-Analysis Architecture", dir="./output", rankdir="TB", node_shape="box")

# Define Components based on metadata
# Core Framework
macros = Box("Macros.h", fillcolor="#e0e0e0", label="Constants, IDs, Units", note="Constants")
data_structs = Box("Event.c/h, CpuList.c/h", fillcolor="#e0e0e0", label="Event Struct, CPU Lists", note="Data Structures")
core_parser = Box("Reader.c/h", fillcolor="#d4e6f1", label="Reader Library", note="Generic parsing loop")
core_handler = Box("EventHandler.c/h", fillcolor="#d4f1e6", label="Handler Structure", note="Callbacks: init, process, finalize")

# Supervisor
supervisor = Box("Xentrace-analysis.c", fillcolor="#f0d4d4", label="Dual-Process Supervisor", note="Forks xentrace & analysis")

# Analysis Examples (Handlers)
io_analysis = Box("blk_io_queues", fillcolor="#f8c8c8", label="I/O Analysis", note="Queue lifecycle, block/unblock")
cpu_time_sharing = Box("cpu_time_sharing", fillcolor="#c8f8c8", label="CPU Analysis", note="CPU time, VCPU/Domain")
sched_latency = Box("cpu_wait", fillcolor="#c8f8c8", label="Scheduling Latency", note="Wait time, micro-observing")
xen_dom_time = Box("xen_dom_time_sharing", fillcolor="#f8f8c8", label="Hypervisor Time", note="Time in hypervisor kernel")
xen_stats = Box("xen_stats", fillcolor="#c8c8f8", label="Basic Counters", note="Exceptions, interrupts, hypercalls")

# Architectural Patterns
reader_handler = Box("Reader-Handler Pattern", fillcolor="#ffe0b2", label="Plugin Architecture", note="Decoupled parsing/analysis")
fsm = Box("Finite State Machine (FSM)", fillcolor="#b2ebf2", label="Event-Driven FSM", note="State transitions, accumulation")
lossy_data = Box("Lossy Data Handler", fillcolor="#ffb74d", label="Reliability Metrics", note="Detect & reset on log lag")

# Build & Docs
build = Box("Makefiles", fillcolor="#eceff1", label="Build System", note="Modular build, shared objects")
docs = Box("doc/", fillcolor="#f5f5f5", label="Documentation", note="Mathematical definitions")

# Diagram Elements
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

# Connections
# Core Framework Dependencies
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> core_parser
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> core_handler
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> data_structs
g += (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats) >> macros

# Supervisor Dependencies
g += supervisor >> core_parser
g += supervisor >> core_handler
g += supervisor >> data_structs
g += supervisor >> macros

# Pattern Connections
g += reader_handler >> core_parser
g += reader_handler >> core_handler
g += fsm >> io_analysis
g += fsm >> cpu_time_sharing
g += fsm >> sched_latency
g += fsm >> xen_dom_time
g += fsm >> xen_stats
g += lossy_data >> (core_parser + core_handler)

# Build & Docs Connections
g += build >> supervisor
g += build >> (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats)
g += build >> (core_parser + core_handler)
g += docs >> core_parser
g += docs >> (io_analysis + cpu_time_sharing + sched_latency + xen_dom_time + xen_stats)

# Input/Output
input_node = FlowInputOutput("Command-Line Flags\n(e.g., --cpu-util, --blk)", fillcolor="#f0f0f0")
output_node = FlowInputOutput("Analysis Reports\n& Stats", fillcolor="#f0f0f0")

g += input_node >> supervisor
g += supervisor >> output_node

# Render
g.render(filename="nikmis_xentrace_architecture")