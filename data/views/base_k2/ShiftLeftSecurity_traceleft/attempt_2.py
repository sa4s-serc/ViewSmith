from graphviz import Digraph

dot = Digraph(
    comment='traceleft architecture',
    format='pdf',
    graph_attr={
        'rankdir': 'LR',
        'bgcolor': '#f5f7fa',
        'dpi': '300',
        'fontname': 'DejaVu Sans',
        'fontsize': '14',
        'splines': 'true',
        'nodesep': '0.45',
        'ranksep': '0.55',
    },
    node_attr={
        'fontname': 'DejaVu Sans',
        'fontsize': '12',
        'style': 'filled,rounded',
        'pad': '0.35',
    },
    edge_attr={
        'fontname': 'DejaVu Sans',
        'fontsize': '11',
        'color': '#5b6b7c',
        'arrowsize': '1.2',
    },
)

# ---------------- Legend ----------------
dot.node(
    'legend',
    label='legend: kernel (C/eBPF) -> codegen -> userspace (Go) -> output',
    shape='box',
    style='dashed,filled',
    fillcolor='#d6eaf8',
    color='#2e86c1',
    fontname='DejaVu Sans',
    fontsize='11',
)

# ================= Layer 1: BPF Kernel =================
dot.node(
    'bpf_hooks',
    label='eBPF hooks\nbpf/trace_events.c\nbattery/handler_*.c\nkprobe / tracepoint instrumentation',
    shape='box3d',
    fillcolor='#2e86c1',
    fontcolor='white',
)
dot.node(
    'bpf_maps',
    label='BPF maps\nnetwork-maps.h\nevents-map.h\nprogram-id-map.h\nBPF_MAP_TYPE_PROG_ARRAY (per-syscall dispatch)',
    shape='cylinder',
    fillcolor='#aed6f1',
    fontcolor='black',
)
dot.node(
    'syscalls',
    label='Traced syscalls\nopen read write chmod chown\nfchmod fchown chmodat fchownat\nmkdir mkdirat close openat\nread_filename  (16+ auto-generated handlers)',
    shape='cylinder',
    fillcolor='#aed6f1',
)
dot.node(
    'net_tcp',
    label='TCP network tracing\nconnect / accept / close / set-state\nIPv4 + IPv6\ntuple->PID maps (inet_csk_accept)',
    shape='cylinder',
    fillcolor='#aed6f1',
)

# ================= Layer 2: Code Generation =================
dot.node(
    'config_proto',
    label='generator/config.proto\nprotobuf schema\n(source of truth)',
    shape='folder',
    fillcolor='#f9e79f',
)
dot.node(
    'metagenerator',
    label='metagenerator/\nbattery/handler.c.tpl\n(template metaprogramming)',
    shape='folder',
    fillcolor='#f9e79f',
)
dot.node(
    'gen_c',
    label='generated C structs\nevent-structs-generated.h\n(identical kernel-side types)',
    shape='folder',
    fillcolor='#f9e79f',
)
dot.node(
    'gen_go',
    label='generated Go structs\nevent-structs-generated.pb.go\nprobe/trace-events-generated.go',
    shape='folder',
    fillcolor='#f9e79f',
)

# ================= Layer 3: Go Runtime =================
dot.node(
    'probe',
    label='probe/probe.go\nBPF program loader\nring-buffer reader\nBPF_MAP_TYPE_PROG_ARRAY consumer',
    shape='box',
    fillcolor='#f5b7b1',
)
dot.node(
    'tracer',
    label='tracer/tracer.go\nper-syscall BPF consumers\ntail-call dispatch\nuntracked probes return immediately',
    shape='box',
    fillcolor='#f5b7b1',
)

# ================= Layer 4: Metrics =================
dot.node(
    'aggregator',
    label='metrics/aggregator.go\nspec-driven aggregation\nexamples/aggregator-spec.json\ngolden outputs\nmulti-event connection tracking',
    shape='box3d',
    fillcolor='#7d3c98',
)
dot.node(
    'output',
    label='metrics/output.go\ngolden-master testing\ntests/test_sys_*.c + .script drivers\nstampwait.h synchronization',
    shape='cylinder',
    fillcolor='#d5f5e3',
)

# ================= Layer 5: CLI =================
dot.node(
    'cli',
    label='cli/main.go\ncli/cmd/trace.go\ncobra-based CLI\nhandler generation\nexamples/config.json',
    shape='terminal',
    fillcolor='#d4c5f9',
)

# ================= Edges: codegen layer =================
dot.edge('config_proto', 'gen_c', label='generates', color='#b7950b')
dot.edge('config_proto', 'gen_go', label='generates', color='#b7950b')
dot.edge('metagenerator', 'gen_c', label='template-driven', color='#b7950b')
dot.edge('gen_c', 'bpf_hooks', label='structs for', dir='back', color='#b7950b')
dot.edge('gen_go', 'tracer', label='structs for', dir='back', color='#b7950b')

# ================= Edges: kernel layer =================
dot.edge('syscalls', 'bpf_maps', label='invokes handlers', color='#117a65')
dot.edge('net_tcp', 'bpf_maps', label='records events', color='#117a65')
dot.edge('bpf_hooks', 'bpf_maps', label='writes via', color='#117a65')

# ================= Edges: kernel -> userspace =================
dot.edge(
    'bpf_maps',
    'probe',
    label='eBPF ring buffer',
    color='#c73e1d',
    penwidth='2.2',
    style='dashed',
)
dot.edge(
    'probe',
    'tracer',
    label='loads BPF program\nreads ring buffer',
    color='#c73e1d',
)
dot.edge('tracer', 'aggregator', label='deserializes protobuf events', color='#c73e1d')

# ================= Edges: metrics & CLI =================
dot.edge(
    'aggregator',
    'output',
    label='aggregates\n(events -> golden output)',
    color='#1e8449',
    penwidth='2.0',
)
dot.edge('tracer', 'cli', label='user interface', color='#7d3c98', style='dashed')
dot.edge('cli', 'aggregator', label='configures', color='#7d3c98', style='dashed')

with dot:
    dot.render('traceleft_architecture', cleanup=True)