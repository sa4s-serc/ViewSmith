from diagrams import Cluster, Cloud, Edge
from diagrams.aws.general import Client, Server, Database, SaaS, SelfHostedApplication
from diagrams.onprem.network import Nginx, HAProxy, Firewall
from diagrams.onprem.database import PostgreSQL
from diagrams.programming.language import Cpp

# Define the clusters for the layered architecture
compiler_cluster = Cluster("Layer 2: DBCompiler", height=2)
engine_cluster = Cluster("Layer 3: DBEngine", height=2)
interface_cluster = Cluster("Layer 1: DBInterface", height=2)

# Define components
controller = Client("DBController", "Entry Point")
bridge = SelfHostedApplication("DBBridge", "Orchestration Pipeline")
lexical_analyzer = Server("LexicalAnalyzer", "Tokenizer (DFA)")
syntax_parser = Server("ISyntaxParser", "LL(1) Parser (Cellular Automaton)")
pile = Server("Pile", "Semantic Analyzer & Code Generator")
table_manager = SaaS("TableManager", "Table Lifecycle & Locking")
file_manager = Server("FileManager", "I/O, Sort, Compress")
db_allocator = Server("DBAllocator", "Custom Memory Manager")

# Define internal edges within layers
compiler_cluster.add(
    Edge(controller, bridge),
    Edge(bridge, lexical_analyzer),
    Edge(lexical_analyzer, syntax_parser),
    Edge(syntax_parser, pile),
    Edge(pile, table_manager),
    Edge(pile, file_manager),
    style="filled",
    fontsize=10
)

engine_cluster.add(
    Edge(file_manager, db_allocator),
    Edge(table_manager, file_manager),
    Edge(file_manager, file_manager), # Represents internal methods: ExternSort, Compress, Join
    style="dashed"
)

interface_cluster.add(
    Edge(controller, table_manager), # Controller can access table manager state
    style="dotted"
)

# Define connections between layers
interface_cluster.add(
    Edge(controller, bridge),
    style="filled",
    color="blue",
    label="Dispatches Queries"
)

engine_cluster.add(
    Edge(table_manager, file_manager),
    style="filled",
    color="green",
    label="Manages I/O & Locks"
)

# Connect layers sequentially
engine_cluster.add(
    Edge(bridge, lexical_analyzer),
    style="filled",
    color="orange",
    label="Compiles SSQL"
)

# Add specific architectural patterns as visual cues where appropriate
# Singleton instances are represented as individual nodes connected to the engine
engine_cluster.add(
    Edge(file_manager, file_manager),
    style="dashed",
    label="Strategy: I/O Adaptation"
)

# Final connections for the main flow
engine_cluster.add(
    Edge(file_manager, file_manager),
    style="dashed",
    label="Strategy: Sorting/Merge"
)

# Add metadata labels to nodes to reflect the summary details
# (In a real graphviz diagram, we might use shapes, but here we rely on the library's node types)
# The diagram shows:
# 1. Layered Architecture (3 distinct clusters)
# 2. Pipeline flow (Lex -> Parse -> Semantics -> Execution)
# 3. Component relationships (Manager -> File, Controller -> Bridge)

# Draw the graph
CompilerView = Graph(
    "rinkako_CStoreDBMS_Architecture",
    engine_cluster,
    interface_cluster,
    compiler_cluster,
    node_attr={'fontname': 'Arial', 'fontcolor': 'black'}
)

CompilerView.render("rinkako_CStoreDBMS_Architecture")