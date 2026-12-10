from diagrams import Diagram, Cluster, Direction
from diagrams.onprem import server, database, network
from diagrams.programming import language, framework
from diagrams.aws.general import Client

with Diagram("rinkako_CStoreDBMS Architecture", show=False, direction=Direction.TOP_BOTTOM):
    # User Interface Layer
    with Cluster("User Interface Layer"):
        user = Client(label="User")
        console = server.label("Console")

    # Compiler Front-End
    with Cluster("Compiler Front-End"):
        lexer = server.label("LexicalAnalyzer\n(DFA)")
        parser = server.label("ISyntaxParser\n(LL(1))")
        semantic = server.label("Pile\n(Semantic)")
        ast_node = server.label("SyntaxTreeNode\n(AST)")
        ir = server.label("DBCProxy\n(IR)")

    # Concurrency & Transaction Manager
    with Cluster("Concurrency & Transaction"):
        pool = server.label("DBConnectionPool\n(Thread Pool)")
        executor = server.label("CSDatabase\n(Dispatcher)")

    # Execution Engine Logic
    with Cluster("Execution Engine"):
        strategy = server.label("Interpreter\n(Strategy Pattern)")
        allocator = server.label("DBAllocator\n(Singleton)")

    # Physical Storage Engine
    with Cluster("Physical Storage Engine"):
        table_mgr = server.label("TableManager")
        file_mgr = server.label("FileManager")
        sort = server.label("ExternSort\n(Merge Sort)")
        compress = server.label("Compress\n(RLE)")
        join = server.label("Join\n(Sorted Merge)")
        db_files = server.label("Columnar DB Files")

    # User to Console
    user ~~~> console

    # Console to Compiler
    console ~~~> lexer
    lexer ~~~> parser
    parser ~~~> semantic

    # Compiler Internal Flow
    lexer ~~~> ast_node
    ast_node ~~~> parser
    parser ~~~> semantic
    semantic ~~~> ir

    # Parser & Semantic to Executor
    parser ~~~> executor
    semantic ~~~> executor

    # Executor Logic
    executor ~~~> strategy
    strategy ~~~> pool

    # Executor to Storage
    executor ~~~> table_mgr
    executor ~~~> file_mgr

    # Storage Components
    file_mgr ~~~> sort
    sort ~~~> compress
    compress ~~~> join
    join ~~~> db_files

    # Memory Management
    allocator ~~~> executor
    allocator ~~~> sort
    allocator ~~~> compress

    # Feedback/Control
    table_mgr ~~~> file_mgr
    db_files ~~~> user