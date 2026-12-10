from diagrams import Cloud, Cluster, Edge, Node, Shape
from diagrams.aws.general import Generic
from diagrams.programming.language import Cpp

# Define the architectural layers as clusters
layer_interface = Cluster("Layer 1: DBInterface", height=2)
layer_compiler = Cluster("Layer 2: DBCompiler", height=2)
layer_engine = Cluster("Layer 3: DBEngine", height=2)

# Define Components using Cpp as the primary language context for the internal logic
# Using Cloud shapes to represent the distinct logical packages mentioned in the metadata
controller = Node("DBController", "Entry Point: CLI, Threading Pools")
bridge = Node("DBBridge", "Orchestration Pipeline")
connection_pool = Node("DBConnectionPool", "Worker Thread Manager")

# Compiler Layer Components
lexical_analyzer = Node("LexicalAnalyzer", "DFA Tokenizer")
syntax_parser = Node("ISyntaxParser", "LL(1) Parser / Map Dispatch")
pile = Node("Pile", "Semantic Analyzer / Code Gen")
dbc_proxy = Node("DBCProxy", "Execution Instructions")

# Engine Layer Components
table_manager = Node("TableManager", "Lifecycle & Locking")
file_manager = Node("FileManager", "I/O, RLE, Sort, Join")
db_allocator = Node("DBAllocator", "Custom Memory Manager")
db_lock = Node("DBLock", "Read/Write Mutex")
db_transaction = Node("DBTransaction", "State Wrapper")

# Import Diagrams
from diagrams import Cloud

# Layer 1: DBInterface
layer_interface.add(controller)
layer_interface.add(bridge)
layer_interface.add(connection_pool)

# Layer 2: DBCompiler
layer_compiler.add(lexical_analyzer)
layer_compiler.add(syntax_parser)
layer_compiler.add(pile)

# Layer 3: DBEngine
layer_engine.add(table_manager)
layer_engine.add(file_manager)
layer_engine.add(db_allocator)
layer_engine.add(db_lock)
layer_engine.add(db_transaction)

# Internal Connections within layers

# Layer 1: Controller -> Bridge -> Pool
layer_interface.add(Edge(controller, bridge), style="dashed", label="CLI Commands")
layer_interface.add(Edge(bridge, connection_pool), style="dashed", label="Query Dispatch")

# Layer 2: Compiler Pipeline
layer_compiler.add(Edge(bridge, lexical_analyzer), style="dashed", label="SSQL Input")
layer_compiler.add(Edge(lexical_analyzer, syntax_parser), style="dashed", label="Tokenize -> DFA")
layer_compiler.add(Edge(syntax_parser, pile), style="dashed", label="LL(1) Map Dispatch")
layer_compiler.add(Edge(pile, dbc_proxy), style="filled", label="Generate Plan")

# Layer 3: Engine Operations
layer_engine.add(Edge(table_manager, db_lock), style="dotted", label="Acquire Lock")
layer_engine.add(Edge(db_lock, db_transaction), style="dotted", label="Transaction Wrap")
layer_engine.add(Edge(db_transaction, file_manager), style="filled", label="Command Routing")
layer_engine.add(Edge(file_manager, db_allocator), style="filled", label="Alloc Buffers")

# Connections Between Layers
layer_compiler.add(Edge(pile, table_manager), style="filled", label="DDL/DML Context")
layer_compiler.add(Edge(pile, file_manager), style="filled", label="DBCProxy Creation")
layer_interface.add(Edge(bridge, lexical_analyzer), style="filled", label="SSQL Compiles")
layer_engine.add(Edge(table_manager, file_manager), style="filled", label="I/O & Locking")
layer_engine.add(Edge(file_manager, db_allocator), style="filled", label="RLE/Sort/Join")

# Singleton Pattern Indication (Self-loops)
layer_engine.add(Edge(db_allocator, db_allocator), style="dashed", color="gray", label="Singleton")
layer_engine.add(Edge(table_manager, table_manager), style="dashed", color="gray", label="Singleton")
layer_engine.add(Edge(file_manager, file_manager), style="dashed", color="gray", label="Singleton")

# Strategy Pattern Indication
layer_engine.add(Edge(file_manager, db_allocator), style="dashed", color="orange", label="Strategy: I/O Adapt")
layer_engine.add(Edge(file_manager, db_allocator), style="dashed", color="purple", label="Strategy: ExternSort")

# Factory Pattern Indication
layer_compiler.add(Edge(syntax_parser, syntax_parser), style="dotted", color="gray", label="Factory: LL1 Map")

# Draw the graph
ArchitectureView = Graph(
    "rinkako_CStoreDBMS_Architecture",
    layer_interface,
    layer_compiler,
    layer_engine,
    node_attr={'fontname': 'Helvetica', 'fontcolor': 'black'},
    edge_attr={'fontname': 'Helvetica', 'fontcolor': 'black'}
)

ArchitectureView.render("rinkako_CStoreDBMS_Architecture")