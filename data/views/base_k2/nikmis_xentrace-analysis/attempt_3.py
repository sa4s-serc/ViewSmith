from graphviz import Digraph

graph = Digraph(
    name="xentrace_analysis_architecture",
    format="png",
    graph_attr={"rankdir": "LR", "bgcolor": "white", "splines": "true"},
    node_attr={"shape": "box", "fontsize": "10", "style": "rounded,filled"},
    edge_attr={"fontsize": "9"},
)

# Title and scope annotations
graph.attr(label="xentrace-analysis Architecture View\n(Reader Library + Handler Plugin Framework)",
           labelloc="t", fontsize="14", fontname="Helvetica-Bold")
graph.node("scope", label="Scope: Entire analysis framework\nReader library + analysis tool plugins\n(32-bit target, -m32)\nDeployment: xentrace collection on Xen",
           shape="note", fillcolor="#F2F2F2", fontsize="9")
graph.node("legend", label="Legend:\n  [blue]  Reader library (shared, no hardcoded analysis)\n  [cyan]  Handler registration / dispatch\n  [grey]  Analysis tool plugins (examples/)\n  -->  event dispatch by event_id",
           shape="note", fillcolor="#FFFFFF", fontsize="9", peripheries=2)

# --- Reader Library (shared core) ---
graph.node("reader", label="Reader Library (src/)",
           fillcolor="#D6EAF8", color="#2E86C1", fontcolor="#1A5276")
graph.node("event_parse", label="Event.c\nBinary event parsing:\ncpu + t_rec record format\nfields: cpu, event_id, ns, tsc, data[5]",
           fillcolor="#D6EAF8", color="#2E86C1", fontcolor="#1A5276")
graph.node("reader_loop", label="Reader.c\nMain analysis loop:\n  1. Load all events\n  2. qsort by ns (once)\n  3. Replay loop\n  4. Lost-record detection:\n     lastNs updated per CPU on gaps",
           fillcolor="#D6EAF8", color="#2E86C1", fontcolor="#1A5276")
graph.node("handler_reg", label="EventHandler.c\nHandler registration:\nevh_register_handler(event_id)\nlist_head per event_id (Composite/Multi-List)",
           fillcolor="#D6EAF8", color="#2E86C1", fontcolor="#1A5276")
graph.node("cpu_list", label="CpuList.c\nPer-CPU timing list\nTotal / average time per CPU",
           fillcolor="#D6EAF8", color="#2E86C1", fontcolor="#1A5276")
graph.node("headers", label="Shared headers (include/)\nEvent.h, EventHandler.h, CpuList.h,\nReader.h, Macros.h, Trace.h, list.h\n+ event ID constants",
           shape="cylinder", fillcolor="#D6EAF8", color="#2E86C1", fontcolor="#1A5276")

graph.edge("headers", "reader", style="dashed", color="#2E86C1", label="declares")
graph.edge("headers", "event_parse", style="dashed", color="#2E86C1", label="declares")
graph.edge("headers", "handler_reg", style="dashed", color="#2E86C1", label="declares")
graph.edge("event_parse", "reader_loop", style="solid", color="#2E86C1", label="parses events")
graph.edge("reader_loop", "handler_reg", style="solid", color="#2E86C1", label="dispatches by event_id")
graph.edge("reader_loop", "cpu_list", style="solid", color="#2E86C1", label="tracks CPU stats")

# --- Analysis Tools (plugins) ---
tools = {
    "trap": "trap\nCount traps in log\n(reference implementation)",
    "cpu_time": "cpu_time_sharing\nCPU utilization per:\n  physical CPU / domain / VCPU\n2D array DomVcpuTimes[25][MAX_VCPU+1]\ncomputes % in finalize()",
    "cpu_wait": "cpu_wait\nScheduling latency:\npairs switch events with\nwake events\nwait_ns = sched_ns - wake_ns\nconsole histogram (NUM_SAMPLES buckets)",
    "xen_time": "xen_dom_time_sharing\nHypervisor vs. guest\ntime breakdown",
    "blk_io": "blk_io_queues\nDisk I/O queue state machine:\n  Queue_state.c / Wait_state.c\nBLOCKED / UNBLOCKED / UNKNOWN\nlost records: infer time from\npreceding event (get_ev_before_lost_records_ns)",
    "xen_stats": "xen_stats\nEvent / exception / interrupt /\nhypcall statistics\nCommon.c proxy facade:\none interface, per-event-type\ncounting, reset on lost records",
}
for name, label in tools.items():
    graph.node(name, label=label, fillcolor="#D9D9D9", color="#404040", fontcolor="#1F2A33")
graph.node("xa", label="xa driver (Xentrace-analysis.c)\nwraps xentrace collection\nmaps option strings to tools:\n  cpu-util, sched-lat, xen-time,\n  disk-queue, stats\nuses sigsuspend to block SIGINT\nduring interactive filename confirmation",
           fillcolor="#E8DAEF", color="#7D3C98", fontcolor="#4A235A")

# --- Tool -> Reader Library edges ---
graph.edge("xa", "reader_loop", style="solid", color="#7D3C98", label="dispatches to")
for name in tools:
    graph.edge(name, "reader_loop", style="dashed", color="#404040", label="links reader lib\n(vpath src/, Externals.h)")
    graph.edge(name, "reader", style="dashed", color="#808080", label="links lib", constraint="false")

# --- Internal plugin details ---
graph.edge("cpu_time", "reader_loop", style="dashed", color="#404040", label="switch_infprev_handler\ncaptures last runtimes", constraint="false")
graph.edge("cpu_wait", "reader_loop", style="dashed", color="#404040", label="switch_infprev data holders\n(pairs switch+wake)", constraint="false")
graph.edge("blk_io", "reader_loop", style="dashed", color="#404040", label="lost-record detection\nintegration", constraint="false")
graph.edge("xen_stats", "cpu_list", style="dashed", color="#404040", label="reuses CPU stats\nfacade (Common.c)", constraint="false")

# --- Layout helpers ---
graph.edge("scope", "reader", style="invis")
graph.edge("legend", "reader", style="invis")

# Render
graph.render("xentrace_analysis_architecture", cleanup=False)
print("rendered: xentrace_analysis_architecture.png")