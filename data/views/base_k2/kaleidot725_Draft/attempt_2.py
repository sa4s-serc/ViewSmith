From `graphviz import Digraph`

graph = Digraph(comment='Draft — MVI Android Note App (Clean Architecture)', format='png')
graph.attr(rankdir='TB', splines='true', nodesep='0.4', ranksep='0.6', bgcolor='#fafafa')
graph.attr('node', fontname='Helvetica', fontsize='9', shape='box', style='rounded,filled')
graph.attr('edge', color='#666', arrowhead='vee')

# ---- Layer clusters ----
app = graph.subgraph(name='cluster_app')
app.attr(label='App Layer — Compose UI · Orbit MVI ViewModels · Koin DI', style='rounded', color='#2c3e50', fontcolor='#2c3e50', fontname='Helvetica-Bold')

domain = graph.subgraph(name='cluster_domain')
domain.attr(label='Domain Layer — Use Cases', style='rounded', color='#8e44ad', fontcolor='#8e44ad', fontname='Helvetica-Bold')

data = graph.subgraph(name='cluster_data')
data.attr(label='Data Layer — Room Persistence', style='rounded', color='#16a085', fontcolor='#16a085', fontname='Helvetica-Bold')

# ---- App layer nodes ----
screens = ['NotebookSelectionScreen', 'MemoGridScreen', 'MemoDetailEditor', 'AddMemoScreen']
for s in screens:
    app.node(s, fillcolor='#ecf0f1', color='#2c3e50')

vms = ['MainViewModel', 'AddMemoViewModel', 'MemoDetailViewModel']
for v in vms:
    app.node(v, fillcolor='#d6eaf8', color='#2980b9')

states = ['NotebookSelectionState', 'MemoState', 'AddMemoState', 'AddMemoDetailState']
for st in states:
    app.node(st, shape='ellipse', fillcolor='#fcf3cf', color='#b7950b')

app.node('SideEffect', shape='ellipse', fillcolor='#f9e79f', color='#e67e22')
app.node('EmomemoApp', fillcolor='#e8daef', color='#7d3c98', penwidth='2.0')
for m in ['appModule', 'domainModule', 'dataModule']:
    app.node(m, shape='point', fillcolor='#e8daef', color='#7d3c98')

# ---- Domain / Data nodes ----
use_cases = [
    'CreateNotebookUseCase', 'RenameNotebookUseCase', 'DeleteNotebookUseCase',
    'GetNotebooksUseCase',
    'CreateMemoUseCase', 'RenameMemoUseCase', 'DeleteMemoUseCase', 'GetMemosUseCase'
]
for uc in use_cases:
    domain.node(uc, fillcolor='#f5eef8', color='#8e44ad')

data.node('RoomDatabase', shape='cylinder', fillcolor='#d5f5e3', color='#27ae60')
data.node('NotebookDao', shape='cylinder', fillcolor='#d5f5e3', color='#27ae60')
data.node('MemoDao', shape='cylinder', fillcolor='#d5f5e3', color='#27ae60')
data.node('NotebookRepository', shape='box', fillcolor='#d5f5e3', color='#27ae60')
data.node('MemoRepository', shape='box', fillcolor='#d5f5e3', color='#27ae60')

# ---- DI wiring (Koin) ----
for m in ['appModule', 'domainModule', 'dataModule']:
    graph.edge('EmomemoApp', m, color='#7d3c98', arrowsize='14')

# ---- Screen → ViewModel bindings ----
bindings = {
    'NotebookSelectionScreen': 'MainViewModel',
    'MemoGridScreen': 'MainViewModel',
    'MemoDetailEditor': 'MemoDetailViewModel',
    'AddMemoScreen': 'AddMemoViewModel',
}
for s, v in bindings.items():
    graph.edge(s, v, color='#2980b9')

# ---- ViewModel → State / SideEffect (Orbit MVI) ----
for v in vms:
    graph.edge(v, 'SideEffect', color='#b7950b', style='dashed')
for v, st in [('MainViewModel', 'NotebookSelectionState'), ('MainViewModel', 'MemoState'),
              ('AddMemoViewModel', 'AddMemoState'), ('MemoDetailViewModel', 'AddMemoDetailState')]:
    graph.edge(v, st, color='#e67e22', style='dashed')

# ---- ViewModel → Use Cases ----
for v in vms:
    for uc in use_cases:
        graph.edge(v, uc, color='#8e44ad', style='dotted', penwidth='1.0')

# ---- Use Cases → Repositories / DAOs (Room Flows) ----
for uc in ['CreateNotebookUseCase', 'RenameNotebookUseCase', 'DeleteNotebookUseCase', 'GetNotebooksUseCase']:
    graph.edge(uc, 'NotebookRepository', color='#27ae60')
    graph.edge(uc, 'NotebookDao', color='#27ae60', style='dotted')
for uc in ['CreateMemoUseCase', 'RenameMemoUseCase', 'DeleteMemoUseCase', 'GetMemosUseCase']:
    graph.edge(uc, 'MemoRepository', color='#27ae60')
    graph.edge(uc, 'MemoDao', color='#27ae60', style='dotted')

# ---- Repository → Room (Flow) ----
graph.edge('NotebookRepository', 'RoomDatabase', color='#27ae60', style='dotted')
graph.edge('MemoRepository', 'RoomDatabase', color='#27ae60', style='dotted')
graph.edge('NotebookDao', 'RoomDatabase', color='#27ae60', style='dotted')
graph.edge('MemoDao', 'RoomDatabase', color='#27ae60', style='dotted')

# ---- Navigation flow (sealed routes) ----
nav = [
    ('NotebookSelectionScreen', 'MemoGridScreen', 'navigate + popBackStack'),
    ('MemoGridScreen', 'MemoDetailEditor', 'navigate'),
    ('MemoDetailEditor', 'AddMemoScreen', 'navigate'),
]
for src, dst, label in nav:
    graph.edge(src, dst, color='#34495e', style='dashed', label=label, fontsize='8')

graph.render('draft_mvi_architecture', cleanup=False)
print('Generated: draft_mvi_architecture.png')