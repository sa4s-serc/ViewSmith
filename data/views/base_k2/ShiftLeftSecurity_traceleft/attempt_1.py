from graphviz import Digraph

dot = Digraph(comment='traceleft architecture', format='pdf')
dot.attr(rankdir='LR', dpi='300', bgcolor='#f5f7fa', fontname='DejaVu Sans', fontsize='14')
dot.attr('node', fontname='DejaVu Sans', fontsize='12', style='filled,rounded', pad='0.35')
dot.attr('edge', fontname='DejaVu Sans', fontsize='11', color='#5b6b7c')

# Legend
dot.node('LEGEND', 'legend: kernel (C/eBPF) -> userspace (Go) -> output', shape='box', style='dashed,filled', fillcolor='#d6eaf8', color='#2e86c1', fontsize='11', label='')

# ---------------- Layer 1: BPF Kernel ----------------
dot.node('BPF_HOOKS', 'eBPF hooks\nbpf/trace_events.c\n(battery/handler_*.c)', shape='box3d', fillcolor='#2e86c1', fontcolor='white', label='')
dot.node('BPF_MAPS', 'BPF maps\nnetwork-maps.h\nevents-map.h\nprogram-id-map.h', shape='cylinder', fillcolor='#aed6f1', label='')
dot.node('SYSCALLS', 'Traced syscalls\nopen read write chmod chown\nmkdir close openat read_filename\n(16+ auto-generated handlers)', shape='cylinder', fillcolor='#aed6f1', label='')
dot.node('NET_TCP', 'TCP network tracing\nconnect/accept/close/set-state\nIPv4 + IPv6\n(tuple->PID maps)', shape='cylinder', fillcolor='#aed6f1', label='')

# ---------------- Layer 2: Codegen ----------------
dot.node('CONFIG_PROTO', 'generator/config.proto\nprotobuf schema\n(source of truth)', shape='folder', fillcolor='#f9e79f', label='')
dot.node('METAGEN', 'metagenerator/\nbattery/handler.c.tpl\n(template metaprogramming)', shape='folder', fillcolor='#f9e79f', label='')
dot.node('GEN_C', 'generated C structs\nbattery/event-structs-generated.h', shape='folder', fillcolor='#f9e79f', label='')
dot.node('GEN_GO', 'generated Go structs\nevent-structs-generated.pb.go\nprobe/trace-events-generated.go', shape='folder', fillcolor='#f9e79f', label='')

# ---------------- Layer 3: Go Runtime ----------------
dot.node('PROBE', 'probe/probe.go\nBPF program loader\nring-buffer reader', shape='box', fillcolor='#f5b7b1', label='')
dot.node('TRACER', 'tracer/tracer.go\nBPF consumers\n(BPF_MAP_TYPE_PROG_ARRAY\nper-syscall dispatch)', shape='box', fillcolor='#f5b7b1', label='')

# ---------------- Layer 4: Metrics ----------------
dot.node('AGG', 'metrics/aggregator.go\nspec-driven aggregation\n(aggregator-spec.json)', fillcolor='#d5f5e3', label='')
dot.node('OUTPUT', 'metrics/output.go\ngolden output\ngolden-master testing', shape='cylinder', fillcolor='#d5f5e3', label='')

# ---------------- Layer 5: CLI ----------------
dot.node('CLI', 'cli/main.go\ncobra-based CLI\nhandler generation', shape='terminal', fillcolor='#d4c5f9', label='')

# ---------------- Edges ----------------
dot.edge('CONFIG_PROTO', 'GEN_C', label='generates', color='#b7950b')
dot.edge('CONFIG_PROTO', 'GEN_GO', label='generates', color='#b7950b')
dot.edge('METAGEN', 'GEN_C', label='template-driven', color='#b7950b')
dot.edge('GEN_C', 'BPF_HOOKS', label='structs for', dir='back', color='#b7950b')
dot.edge('GEN_GO', 'TRACER', label='structs for', dir='back', color='#b7950b')

dot.edge('BPF_HOOKS', 'BPF_MAPS', label='writes', color='#117a65')
dot.edge('SYSCALLS', 'BPF_MAPS', label='invokes handlers', color='#117a65')
dot.edge('NET_TCP', 'BPF_MAPS', label='records events', color='#117a65')

dot.edge('BPF_MAPS', 'PROBE', label='eBPF ring buffer',
         color='#c73e1d', penwidth='2.2', style='dashed')
dot.edge('PROBE', 'TRACER', label='loads BPF\nreads ring buffer', color='#c73e1d')
dot.edge('TRACER', 'AGG', label='deserializes protobuf\nevents', color='#c73e1d')
dot.edge('AGG', 'OUTPUT', label='aggregates', color='#1e8449')
dot.edge('TRACER', 'CLI', label='user interface', color='#7d3c98', style='dashed')
dot.edge('CLI', 'TRACER', label='interaction', color='#7d3c98', style='dashed')

with dot:
    dot.render('traceleft_architecture', cleanup=True)