from graphviz import Digraph

dot = Digraph(
    comment='FluxSurfer: Graph-Based Simulation of Finite-State Quantum Systems',
    format='png',
    graph_attr={'rankdir': 'LR', 'bgcolor': 'white'},
    node_attr={'shape': 'box', 'style': 'rounded,filled', 'fontname': 'Helvetica'},
    edge_attr={'fontname': 'Helvetica', 'fontsize': '10'},
)

# Subsystem: Quantum System Modeling
quantum_system = dot.node(
    'quantum_system', 'QuantumSystem\n(C++17)', shape='box3d', fillcolor='#dbeafe',
    style='rounded,filled', color='#1e40af', penwidth='2'
)
niveau_class = dot.node(
    'niveau_class', 'Niveau Class\n(Energy Levels)', shape='note',
    fillcolor='#dcfce7', style='rounded,filled', color='#166534'
)
binary_id = dot.node(
    'binary_id', 'BinaryNumber /\nbinaryNumberUtility.py', shape='cylinder',
    fillcolor='#fef9c3', style='rounded,filled', color='#854d0e'
)
fermi_dirac = dot.node(
    'fermi_dirac', 'Fermi-Dirac\nDistribution', shape='note',
    fillcolor='#f3e8ff', style='rounded,filled', color='#7e22ce'
)
graph_abstraction = dot.node(
    'graph_abstraction', 'Graph Abstraction\n(States=Nodes, Transitions=Edges)',
    shape='component', fillcolor='#e0f2fe', style='rounded,filled', color='#0369a1'
)

# Solver hierarchy
solver_base = dot.node(
    'solver_base', 'Solver (base class)\nsolve()', shape='component',
    fillcolor='#dbeafe', style='rounded,filled', color='#1e40af'
)
ode_solver = dot.node(
    'ode_solver', 'ODE Solvers\n(ODE master-equation,\nRichardson extrapolation)', shape='component',
    fillcolor='#bfdbfe', style='rounded,filled', color='#1e40af'
)
wanderer = dot.node(
    'wanderer', 'Wanderer (Monte Carlo)\nGraph-walker histogram', shape='component',
    fillcolor='#dcfce7', style='rounded,filled', color='#166534'
)

# Strategy interfaces
single_step_scheme = dot.node(
    'single_step_scheme', 'SingleStepScheme\n(EulerForward impl)', shape='note',
    fillcolor='#fce7f3', style='rounded,filled', color='#9d174d'
)
random_source = dot.node(
    'random_source', 'RandomSource\n(Pluggable strategies)', shape='note',
    fillcolor='#fce7f3', style='rounded,filled', color='#9d174d'
)

# Experiment management
experiment = dot.node(
    'experiment', 'Experiment\nWorker threads +\nWorkSource queue', shape='component',
    fillcolor='#ede9fe', style='rounded,filled', color='#3730a3'
)
work_source = dot.node(
    'work_source', 'WorkSource\n(Shared job queue)', shape='cylinder',
    fillcolor='#e0f2fe', style='rounded,filled', color='#0369a1'
)
stop_flag = dot.node(
    'stop_flag', 'Stop Flag\n(Mutex-protected)', shape='pre', fillcolor='#fee2e2',
    style='rounded,filled', color='#b91c1c'
)

# Data persistence & post-processing
meta_data_set = dot.node(
    'meta_data_set', 'MetaDataSet\nData Access / Abstract Factory', shape='component',
    fillcolor='#fef3c7', style='rounded,filled', color='#b45309'
)
graphml_file = dot.node(
    'graphml_file', '.graphml\n(nodes, occupations,\nedge probabilities)', shape='file',
    fillcolor='#f8fafc', style='rounded,filled', color='#334155'
)
metadata_json = dot.node(
    'metadata_json', 'METADATA.json\n(Human-readable)', shape='note',
    fillcolor='#f1f5f9', style='rounded,filled', color='#475569'
)
metadata_csv = dot.node(
    'metadata_csv', 'METADATA.csv\n(Human-readable)', shape='note',
    fillcolor='#f1f5f9', style='rounded,filled', color='#475569'
)
python_tools = dot.node(
    'python_tools', 'Python Tools\n(tools/ parsing, plotting)', shape='cylinder',
    fillcolor='#dcfce7', style='rounded,filled', color='#166534'
)

# Design patterns
template_method = dot.node(
    'template_method', 'Template Method\nQuantumSystem::getProbabilities', shape='note',
    fillcolor='#e0f2fe', style='rounded,filled', color='#0369a1'
)
strategy_pattern = dot.node(
    'strategy_pattern', 'Strategy Pattern\nSingleStepScheme / RandomSource', shape='note',
    fillcolor='#e0f2fe', style='rounded,filled', color='#0369a1'
)

# Time-marked data
time_marked = dot.node(
    'time_marked', 'Time-Marked Data\n(init/actualization timestamps)', shape='note',
    fillcolor='#fef9c3', style='rounded,filled', color='#854d0e'
)

# Cross-cutting annotations
annotations = [
    ('quantum_system', 'Graph Abstraction Pattern:\nphysics mapped to directed graph'),
    ('solver_base', 'Template Method:\ninitialization vs actualization'),
    ('single_step_scheme', 'Strategy Pattern:\ninterchangeable algorithms'),
    ('random_source', 'Strategy Pattern:\npluggable randomness'),
    ('meta_data_set', 'Data Access / Abstract Factory:\nboth human & machine formats'),
]

# Connections
dot.edge(quantum_system, graph_abstraction, label='uses', style='dashed')
dot.edge(graph_abstraction, niveau_class, label='states via', style='dotted')
dot.edge(quantum_system, binary_id, label='unique IDs', style='dotted')
dot.edge(quantum_system, fermi_dirac, label='physical params', style='dotted')
dot.edge(quantum_system, solver_base, label='solves', style='solid', penwidth='2')
dot.edge(solver_base, ode_solver, label='extends', style='dashed')
dot.edge(solver_base, wanderer, label='extends', style='dashed')
dot.edge(ode_solver, single_step_scheme, label='via interface', style='dotted')
dot.edge(wanderer, random_source, label='via interface', style='dotted')
dot.edge(experiment, work_source, label='manages', style='solid', penwidth='1.5')
dot.edge(work_source, stop_flag, label='terminated by', style='dotted')
dot.edge(experiment, solver_base, label='executes', style='solid', penwidth='1.5')
dot.edge(quantum_system, meta_data_set, label='persists', style='solid', penwidth='1')
dot.edge(meta_data_set, graphml_file, label='writes', style='solid')
dot.edge(meta_data_set, metadata_json, label='writes', style='solid')
dot.edge(meta_data_set, metadata_csv, label='writes', style='solid')
dot.edge(graphml_file, python_tools, label='analyzed by', style='dashed')
dot.edge(template_method, quantum_system, label='applies to', style='dotted')
dot.edge(strategy_pattern, single_step_scheme, label='implements', style='dotted')
dot.edge(strategy_pattern, random_source, label='implements', style='dotted')
dot.edge(time_marked, quantum_system, label='enabled by', style='dotted')

# Legend note
legend = dot.node(
    'legend', 'Legend:\nblue=core classes, green=MCC/utilities, amber=strategy interfaces,\npurple=experiment mgmt, pink=persistence, teal=time-marked data',
    shape='note', fillcolor='#ffffff', style='rounded', color='#334155'
)

dot.render('fluxsurfer_architecture', cleanup=True)
print("Diagram rendered to fluxsurfer_architecture.png")