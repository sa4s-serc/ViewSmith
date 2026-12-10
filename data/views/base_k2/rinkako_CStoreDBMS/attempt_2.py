import graphviz

# ---------------------------------------------------------------------------
# CStoreDBMS -- Layered architecture: DBInterface / DBCompiler / DBBase / DBEngine
# ---------------------------------------------------------------------------
dot = graphviz.Digraph(
    comment="CStoreDBMS Query Pipeline & Storage Engine",
    format="svg",
    engine="dot",
)

# Global graph settings
dot.attr(rankdir="TB", splines="true", nodesep="0.55", ranksep="0.7",
         bgcolor="white", fontname="Helvetica", size="11")

# Style helpers
def style_frontend(**kw):
    return {**dict(fillcolor="#dbe9f6", shape="box", style="rounded,filled",
                  fontname="Helvetica", fontsize=11),
            **kw}

def style_engine(**kw):
    return {**dict(fillcolor="#e2efda", shape="box", style="rounded,filled",
                  fontname="Helvetica", fontsize=11),
            **kw}

def style_pool(**kw):
    return {**dict(fillcolor="#fff2cc", shape="box", style="rounded,filled",
                  fontname="Helvetica", fontsize=11),
            **kw}

def style_storage(**kw):
    return {**dict(fillcolor="#f4b183", shape="cylinder", style="filled",
                  fontname="Helvetica", fontsize=10),
            **kw}

def style_note(**kw):
    return {**dict(fillcolor="white", shape="note", style="filled",
                   fontname="Helvetica", fontsize=9),
            **kw}

# ---------------------------------------------------------------------------
# Package layer nodes
# ---------------------------------------------------------------------------
dot.node("DBInterface", "DBInterface\n(REPL/CLI entry,\nDBController,\nDBConnectionPool)", **style_frontend())
dot.node("DBCompiler", "DBCompiler\n(Lexer, LL(1) Parser,\nSemantic Analyzer)", **style_frontend())
dot.node("DBBase", "DBBase\n(DBObject, DBMarcos.h,\nDBCommonUtils.hpp)", **style_frontend())
dot.node("DBEngine", "DBEngine\n(FileManager, TableManager,\nDBAllocator, DBLock)", **style_engine())

# ---------------------------------------------------------------------------
# Frontend / concurrency nodes
# ---------------------------------------------------------------------------
dot.node("DBBridge", "DBBridge\n(compile-execute\nbridge)", **style_pool())
dot.node("TransactionPool", "DBConnectionPool\n(4 worker threads,\nquery queue, DBTransaction)", **style_pool())

# ---------------------------------------------------------------------------
# Compiler pipeline nodes
# ---------------------------------------------------------------------------
dot.node("Lexer", "Lexer\n(tokenizer, Token stream,\nJump())", **style_frontend())
dot.node("Parser", "Parser\n(LL(1), 71x36 parse table,\nHomura())", **style_frontend())
dot.node("IPile", "IPile\n(tree-walker Mise)", **style_frontend())

# ---------------------------------------------------------------------------
# Proxy / execution nodes
# ---------------------------------------------------------------------------
dot.node("DBCProxy", "DBCProxy\n(opCode, opTable, PrimaryPi,\nPi, PiType, DefaPi)", **style_note())
dot.node("CSDatabase", "CSDatabase\n(opCode dispatch:\nload, retrieve, compress,\njoin, count, create)", **style_engine())

# ---------------------------------------------------------------------------
# Storage engine nodes
# ---------------------------------------------------------------------------
dot.node("TableFiles", "Table column files\n(Table_colName.db,\n4KB pages)", **style_storage())
dot.node("InMemoryTables", "In-memory tables\n(pageBuf, maxChar, pagePtr)", **style_storage())
dot.node("TempSortFiles", "temp_exSort* run files\n(ExternSort)", **style_storage())
dot.node("CompressedFiles", "Compressed files\n(RLE: (value, length) pairs)", **style_storage())
dot.node("JoinOutput", "Join output\n(joined_orderkey.db,\njoined_custkey.db)", **style_storage())

# ---------------------------------------------------------------------------
# Legend / annotation node
# ---------------------------------------------------------------------------
dot.node("Legend",
         "Legend\n\nblue  = query flow (compile -> execute)\nred   = storage execution\ngreen = concurrency / bridge\ndashed= storage internals\nnote  = annotations",
         **style_note())

# ---------------------------------------------------------------------------
# Edges: layering
# ---------------------------------------------------------------------------
dot.edge("DBBase", "DBInterface", style="invis")
dot.edge("DBInterface", "DBCompiler", color="#5bc0de", label="issues SQL\n(3-stage compile)")
dot.edge("DBCompiler", "CSDatabase", color="#5bc0de", label="produces DBCProxy")

# CSDatabase dispatch
dot.edge("DBCProxy", "CSDatabase", color="#5bc0de", label="dispatch on opCode")
dot.edge("CSDatabase", "DBEngine", color="#d9534f", label="executes")

# Concurrency / bridge path
dot.edge("DBInterface", "TransactionPool", color="#5bc0de", label="REPL/CLI entry")
dot.edge("TransactionPool", "DBBridge", color="#5bc0de", label="queues transaction")
dot.edge("DBBridge", "CSDatabase", color="#5bc0de", label="bridge:\ncompile-execute")

# Storage internals (dotted)
dot.edge("DBEngine", "TableFiles", color="#8a6d3b", style="dotted", label="persists pages")
dot.edge("DBEngine", "InMemoryTables", color="#8a6d3b", style="dotted", label="LoadTableBatch")
dot.edge("TableFiles", "InMemoryTables", color="#8a6d3b", style="dotted", label="read/write pages")

# Compiler pipeline
dot.edge("Lexer", "Parser", color="#5bc0de", label="tokens")
dot.edge("Parser", "IPile", color="#5bc0de", label="AST")
dot.edge("IPile", "DBCProxy", color="#5bc0de", label="semantic result")

# Execution paths from CSDatabase to storage
dot.edge("CSDatabase", "TableFiles", color="#d9534f", label="load/retrieve")
dot.edge("CSDatabase", "TempSortFiles", color="#d9534f", label="ExternSort (multi-way merge)")
dot.edge("CSDatabase", "CompressedFiles", color="#d9534f", label="Compress (RLE)")
dot.edge("CSDatabase", "JoinOutput", color="#d9534f", label="Join (sorted hash-join)")

# Derived-file flows
dot.edge("InMemoryTables", "CompressedFiles", color="#8a6d3b", style="dotted", label="RLE runs")
dot.edge("InMemoryTables", "JoinOutput", color="#8a6d3b", style="dotted", label="joined keys")
dot.edge("TempSortFiles", "InMemoryTables", color="#8a6d3b", style="dotted", label="merged runs")

# ---------------------------------------------------------------------------
# Render
# ---------------------------------------------------------------------------
dot.render("cstore_dbsimple", cleanup=False)
print("Diagram written to cstore_dbsimple.svg / cstore_dbsimple.png")