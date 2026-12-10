from graphviz import Digraph

dot = Digraph(
    comment='FluxSurfer: Graph-Based Simulation of Finite-State Quantum Systems',
    format='png',
    graph_attr={'rankdir': 'LR', 'bgcolor': 'white', 'pad': '0.5'},
    node_attr={'fontname': 'Helvetica'},
    edge_attr={'fontname': 'Helvetica', 'fontsize': '10'},
)

# --- Modeling layer ---
quantum_system = dot.node(
    'quantum_system', 'QuantumSystem\n(C++17 core)', shape='box3d',
    fillcolor='#dbeafe', style='rounded,filled', color='#1e40af', penwidth='2',
)
graph_abstraction = dot.node(
    'graph_abstraction', 'Graph Abstraction Pattern\n(states = nodes,\ntransitions = weighted edges)',
    shape='component', fillcolor='#e0f2fe', style='rounded,filled',
    color='#0369a1', penwidth='1.5'
)
niveau_class = dot.node(
    'niveau_class', 'Niveau Class\n(energy levels: name, energy, spin, charge)',
    shape='note', fillcolor='#dcfce7', style='rounded,filled',
    color='#166534', penwidth='1'
)
binary_id = dot.node(
    'binary_id', 'BinaryNumber /\nbinaryNumberUtility.py\n(unique state IDs)',
    shape='cylinder', fillcolor='#fef9c3', style='rounded,filled',
    color='#854d0e', penwidth='1'
)
fermi_dirac = dot.node(
    'fermi_dirac', 'Fermi-Dirac Distribution\n(chemical potential, temperature)',
    shape='note', fillcolor='#f3e8ff', style='rounded,filled',
    color='#7e22ce', penwidth='1'
)

# --- Solver layer ---
solver_base = dot.node(
    'solver_base', 'Solver (base class)\nsolve()',
    shape='component', fillcolor='#dbeafe', style='rounded,filled',
    color='#1e40af', penwidth='2'
)
ode_solver = dot.node(
    'ode_solver', 'ODE Solvers\n(master equation,\nRichardson extrapolation)',
    shape='component', fillcolor='#bfdbfe', style='rounded,filled',
    color='#1e40af', penwidth='1.5'
)
wanderer = dot.node(
    'wanderer', 'Wanderer (Monte Carlo)\ngraph-walker histogram',
    shape='component', fillcolor='#dcfce7', style='rounded,filled',
    color='#166534', penwidth='1.5'
)

# --- Strategy interfaces ---
single_step_scheme = dot.node(
    'single_step_scheme', 'SingleStepScheme\n(EulerForward impl)',
    shape='note', fillcolor='#fce7f3', style='rounded,filled',
    color='#9d174d', penwidth='1'
)
random_source = dot.node(
    'random_source', 'RandomSource\n(pluggable strategies)',
    shape='note', fillcolor='#fce7f3', style='rounded,filled',
    color='#9d174d', penwidth='1'
)

# --- Parallel experiment management ---
experiment = dot.node(
    'experiment', 'Experiment\n(worker threads,\nshared job queue)',
    shape='component', fillcolor='#ede9fe', style='rounded,filled',
    color='#3730a3', penwidth='2'
)
work_source = dot.node(
    'work_source', 'WorkSource\n(shared job queue,\nprocessed jobs retained)',
    shape='cylinder', fillcolor='#e0f2fe', style='rounded,filled',
    color='#0369a1', penwidth='1.5'
)
stop_flag = dot.node(
    'stop_flag', 'Stop Flag\n(mutex-protected)',
    shape='pre', fillcolor='#fee2e2', style='rounded,filled',
    color='#b91c1c', penwidth='1'
)

# --- Persistence / post-processing ---
meta_data_set = dot.node(
    'meta_data_set', 'MetaDataSet\n(data access / abstract factory)',
    shape='component', fillcolor='#fef3c7', style='rounded,filled',
    color='#b45309', penwidth='1.5'
)
graphml_file = dot.node(
    'graphml_file', '.graphml\n(nodes, occupations,\ntransition probabilities)',
    shape='file', fillcolor='#f8fafc', style='rounded,filled',
    color='#334155', penwidth='1'
)
metadata_json = dot.node(
    'metadata_json', 'METADATA.json\n(Human-readable)', shape='note',
    fillcolor='#f1f5f9', style='rounded,filled', color='#475569', penwidth='1'
)
metadata_csv = dot.node(
    'metadata_csv', 'METADATA.csv\n(tabular metadata)', shape='note',
    fillcolor='#f1f5f9', style='rounded,filled', color='#475569', penwidth='1'
)
python_tools = dot.node(
    'python_tools', 'Python Tools (tools/)\nparse graphml, plotting',
    shape='cylinder', fillcolor='#dcfce7', style='rounded,filled',
    color='#166534', penwidth='1'
)

# --- Cross-cutting concerns ---
time_marked = dot.node(
    'time_marked', 'Time-Marked Data\n(init / actualization timestamps)',
    shape='note', fillcolor='#fef9c3', style='rounded,filled',
    color='#854d0e', penwidth='1'
)

# --- Layered layout clusters ---
# Modeling
dot.attr('cluster_modeling', style='rounded,dashed', color='#64748b',
         fillcolor='#f8fafc', label='Model: Quantum System')
dot.node('modeling_cluster', 'Modeling', shape='point', color='#64748b')
# Solver
dot.attr('cluster_solver', style='rounded,dashed', color='#1e40af',
         fillcolor='#eff6ff', label='Solver: Numerical & Stochastic')
dot.node('solver_cluster', 'Solver', shape='point', color='#1e40af')
# Strategy
dot.attr('cluster_strategy', style='rounded,dashed', color='#9d174d',
         fillcolor='#fef2f7', label='Strategy')
dot.node('strategy_cluster', 'Strategy', shape='point', color='#9d174d')
# Experiment
dot.attr('cluster_experiment', style='round,dashed', color='#3730a3',
         fillcolor='#f5f3ff', label='Experiment (Parallel)')
dot.node('experiment_cluster', 'Experiment', shape='point', color='#3730a3')
# Persistence
dot.attr('cluster_persistence', style='rounded,dashed', color='#b45309',
         fillcolor='#fffbeb', label='Persistence / Post-Processing')
dot.node('persistence_cluster', 'Persistence', shape='point', color='#b45309')

# --- Edges ---
dot.edge(quantum_system, graph_abstraction, label='uses', style='dashed', penwidth='1.5')
dot.edge(graph_abstraction, niveau_class, label='states', style='dotted')
dot.edge(quantum_system, binary_id, label='unique IDs', style='dotted')
dot.edge(quantum_system, fermi_dirac, label='physics', style='dotted')
dot.edge(quantum_system, time_marked, label='tracks', style='dotted')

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

# --- Legend ---
legend = dot.node(
    'legend',
    'Legend\n'
    'blue   = core classes / graph abstraction\n'
    'green  = utilities / Monte Carlo\n'
    'amber  = strategy interfaces\n'
    'violet = parallel experiment mgmt\n'
    'orange = persistence & post-processing\n'
    'dashed = usage / extension / write\n'
    'dotted = interface / data flow',
    shape='note', fillcolor='#ffffff', style='rounded', color='#334155',
    fontsize='9', penwidth='1'
)

dot.render('fluxsurfer_architecture', cleanup=True)
print("Diagram rendered to fluxsurfer_architecture.png")