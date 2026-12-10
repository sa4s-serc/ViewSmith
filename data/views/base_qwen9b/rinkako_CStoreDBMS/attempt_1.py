from diagrams import Diagram, Cluster
from diagrams.onprem import database, server, container, storage, network
from diagrams.programming import framework, language
from diagrams import Direction
from diagrams.aws.general import Client
from diagrams.generic import blank

with Diagram("rinkako_CStoreDBMS Architecture", show=False, direction=Direction.TOP_BOTTOM):
    with Cluster("User Interface Layer"):
        user = Client(label="User")
        console = server.label("Console\n(SSQL Input)")
    
    with Cluster("Compiler Front-End"):
        lexer = server.label("LexicalAnalyzer\n(DFA Tokenizer)")
        parser = server.label("ISyntaxParser\n(LL(1) Recursive)")
        semantic = server.label("Pile\n(Semantic Analysis)")
        ast = server.label("SyntaxTreeNode\n(AST)")
        ir = server.label("DBCProxy\n(IR)")
    
    with Cluster("Concurrency & Transaction"):
        pool = server.label("DBConnectionPool\n(Thread Pool)")
        dispatcher = server.label("CSDatabase\n(Executor)")
    
    with Cluster("Execution Engine Logic"):
        strategy = server.label("Interpreter\n(Strategy Pattern)")
        alloc = server.label("DBAllocator\n(Singleton)")
    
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
    
    # Compiler Flow
    lexer ~~~> ast
    ast ~~~> parser
    parser ~~~> semantic
    semantic ~~~> ir
    
    # Parser & Semantic to Executor
    parser ~~~> dispatcher
    semantic ~~~> dispatcher
    
    # Executor Logic
    dispatcher ~~~> strategy
    strategy ~~~> pool
    
    # Executor to Storage
    dispatcher ~~~> table_mgr
    dispatcher ~~~> file_mgr
    
    # Storage Components
    file_mgr ~~~> sort
    sort ~~~> compress
    compress ~~~> join
    join ~~~> db_files
    
    # Memory Management
    alloc ~~~> dispatcher
    alloc ~~~> sort
    alloc ~~~> compress
    
    # Feedback/Control
    table_mgr ~~~> file_mgr
    db_files ~~~> user