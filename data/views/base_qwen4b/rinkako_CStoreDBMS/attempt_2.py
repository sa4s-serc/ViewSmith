from diagrams import Graph, Cluster, Edge
from diagrams.aws.general import Client, Server, Database, SelfHostedApplication
from diagrams.programming.language import Cpp

# Define the clusters for the layered architecture
interface_cluster = Cluster("Layer 1: DBInterface", height=2)
compiler_cluster = Cluster("Layer 2: DBCompiler", height=2)
engine_cluster = Cluster("Layer 3: DBEngine", height=2)

# Define components
controller = Client("DBController", "Entry Point: CLI, Threading")
bridge = SelfHostedApplication("DBBridge", "Orchestration Pipeline")
lexical_analyzer = Server("LexicalAnalyzer", "DFA Tokenizer")
syntax_parser = Server("ISyntaxParser", "LL(1) Parser")
pile = Server("Pile", "Semantic Analyzer & Code Gen")
table_manager = SelfHostedApplication("TableManager", "Table Lifecycle & Locking")
file_manager = Server("FileManager", "I/O, Sort, Compress, Join")
db_allocator = Server("DBAllocator", "Custom Memory Manager")
db_lock = Server("DBLock", "Read/Write Mutex")
db_transaction = Server("DBTransaction", "Transaction Wrapper")

# Define internal edges within layers
# Layer 1: Interface
interface_cluster.add(Edge(controller, bridge), style="filled", color="blue", label="Dispatches Queries")
# Layer 2: Compiler Pipeline
compiler_cluster.add(Edge(bridge, lexical_analyzer), style="dashed", label="Input")
compiler_cluster.add(Edge(lexical_analyzer, syntax_parser), style="dashed", label="DFA -> DFA")
compiler_cluster.add(Edge(syntax_parser, pile), style="dashed", label="LL(1) Map Dispatch")
compiler_cluster.add(Edge(pile, table_manager), style="filled", label="DDL/DML Context")
compiler_cluster.add(Edge(pile, file_manager), style="filled", label="DBCProxy Creation")
# Layer 3: Engine
engine_cluster.add(Edge(table_manager, db_lock), style="dotted", label="Acquires Lock")
engine_cluster.add(Edge(db_lock, db_transaction), style="dotted", label="Transaction State")
engine_cluster.add(Edge(file_manager, db_allocator), style="filled", label="Memory Allocation")

# Connections between layers
# Compiler outputs to Engine
interface_cluster.add(Edge(bridge, lexical_analyzer), style="filled", color="orange", label="SSQL Compiles")
engine_cluster.add(Edge(table_manager, file_manager), style="filled", color="green", label="I/O & Locking")
engine_cluster.add(Edge(file_manager, db_allocator), style="filled", color="purple", label="RLE/Sort/Join")

# Add architectural patterns
# Singleton instances
engine_cluster.add(Edge(db_allocator, db_allocator), style="dashed", label="Singleton: Instance")
engine_cluster.add(Edge(table_manager, table_manager), style="dashed", label="Singleton: Instance")
engine_cluster.add(Edge(file_manager, file_manager), style="dashed", label="Singleton: Instance")

# Strategy Pattern (I/O Adaptation)
engine_cluster.add(Edge(file_manager, db_allocator), style="dashed", label="Strategy: I/O Adaptation")
engine_cluster.add(Edge(file_manager, db_allocator), style="dashed", label="Strategy: ExternSort")

# Factory Pattern (LL1Parser Map)
compiler_cluster.add(Edge(syntax_parser, syntax_parser), style="dotted", label="Factory: LL1 Map")

# Final connections for the main flow
engine_cluster.add(Edge(file_manager, file_manager), style="dashed", label="Strategy: Sorting/Merge")

# Draw the graph
CompilerView = Graph(
    "rinkako_CStoreDBMS_Architecture",
    interface_cluster,
    compiler_cluster,
    engine_cluster,
    node_attr={'fontname': 'Arial', 'fontcolor': 'black'}
)

CompilerView.render("rinkako_CStoreDBMS_Architecture")