import graphviz

dot = graphviz.Digraph(
    comment="CStoreDBMS Query Pipeline & Storage Engine",
    format="svg",
    engine="dot",
)

# Style definitions
style_base = {
    "fillcolor": "lightgrey",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
}

style_frontend = {
    "fillcolor": "#dbe9f6",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
    "fontsize": 12,
}
style_engine = {
    "fillcolor": "#e2efda",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
    "fontsize": 12,
}
style_pool = {
    "fillcolor": "#fff2cc",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
    "fontsize": 12,
}
style_data = {
    "fillcolor": "#f4b183",
    "shape": "cylinder",
    "style": "filled",
    "fontname": "Helvetica",
    "fontsize": 11,
}
style_note = {
    "fillcolor": "white",
    "shape": "note",
    "style": "filled",
    "fontname": "Helvetica",
    "fontsize": 10,
}

# Nodes representing the four packages / concerns
dot.node(
    "DBInterface",
    "DBInterface\n(REPL / CLI /\nDBController,\nDBConnectionPool)",
    **{**style_base, **style_frontend},
)
dot.node(
    "DBCompiler",
    "DBCompiler\n(Lexer, LL(1) Parser,\nSemantic Analyzer)",
    **{**style_base, **style_frontend},
)
dot.node(
    "DBBase",
    "DBBase\n(DBObject,\nDBMarcos.h,\nDBCommonUtils.hpp)",
    **{**style_base, **style_frontend},
)
dot.node(
    "DBEngine",
    "DBEngine\n(FileManager,\nTableManager, DBAllocator)",
    **{**style_base, **style_engine},
)

# Data / storage nodes
dot.node("TableFiles", "Column Files\n(Table_colName.db,\n4KB pages)", **style_data)
dot.node(
    "InMemoryTables",
    "In-Memory Tables\n(pageBuf,\nmaxChar, pagePtr)",
    **{**style_data, "shape": "cylinder"},
)
dot.node(
    "TempSortFiles",
    "Temp Sort Files\n(temp_exSort*)\n(run files)",
    **{**style_data, "shape": "cylinder"},
)

# Execution engine & concurrency nodes
dot.node(
    "CSDatabase",
    "CSDatabase\n(opCode dispatch:\nload, retrieve, compress,\njoin, count, create...)",
    **{**style_base, **style_engine},
)
dot.node(
    "TransactionPool",
    "DBConnectionPool\n(4 threads, query queue,\nDBTransaction wrapper)",
    **{**style_pool},
)
dot.node(
    "DBBridge",
    "DBBridge\n(connection pumping\n/ compile-execute\nbridge)",
    **style_pool,
)

# Derived-result node (proxy semantics)
dot.node(
    "DBCProxy",
    "DBCProxy\n(opCode, opTable,\nPrimaryPi, Pi,\nPiType, DefaPi)",
    **style_note,
)

# Nodes for derived-file operations
dot.node(
    "CompressedFiles",
    "Compressed Files\n(RLE: (value, length)\npairs)",
    **{**style_data, "shape": "cylinder"},
)
dot.node(
    "JoinOutput",
    "Join Output\n(joined_orderkey.db,\njoined_custkey.db)",
    **{**style_data},
)

# Connectors: package layers
dot.edge("DBInterface", "DBCompiler", label="issues statements\n(3-stage compile)")
dot.edge("DBCompiler", "CSDatabase", label="produces DBCProxy\n(opCode dispatch)")
dot.edge("CSDatabase", "DBEngine", label="execution", color="#d9534f")
dot.edge("DBEngine", "DBBase", label="shared utilities", style="dashed")
dot.edge(
    "DBInterface",
    "TransactionPool",
    label="REPL/CLI entry",
    color="#5bc0de",
)
dot.edge(
    "TransactionPool",
    "DBBridge",
    label="queues transaction",
    color="#5bc0de",
)
dot.edge(
    "DBBridge",
    "CSDatabase",
    label="executes via compile",
    color="#5bc0de",
)

# Storage engine relationships
dot.edge(
    "DBEngine",
    "TableFiles",
    label="persists pages",
    style="dotted",
    color="#8a6d3b",
)
dot.edge(
    "FileManager",
    "TableFiles",
    label=None,
    style="invis",
)
dot.edge(
    "DBEngine",
    "InMemoryTables",
    label="LoadTableBatch\n(pageBuf, pagePtr)",
    style="dotted",
    color="#8a6d3b",
)
dot.edge(
    "DBAllocator",
    "InMemoryTables",
    label="block pool\n(tableName@col#transId)",
    style="dotted",
    color="#8a6d3b",
)
dot.edge(
    "TableManager",
    "TableFiles",
    label="metadata\n(dbconf)",
    style="dotted",
    color="#8a6d3b",
)
dot.edge(
    "TableManager",
    "InMemoryTables",
    label="registry",
    style="dotted",
    color="#8a6d3b",
)

# Query pipeline: compile stages
dot.edge("DBCompiler", "DBCProxy", label="semantic result\n(tree-walker Mise)", style="dashed")
dot.edge(
    "DBCProxy",
    "CSDatabase",
    label="dispatch on opCode",
    style="dashed",
    color="#5bc0de",
)

# Execution paths: storage operations
dot.edge(
    "CSDatabase",
    "CompressedFiles",
    label="Compress (RLE)",
    style="solid",
    color="#d9534f",
)
dot.edge(
    "CompressedFiles",
    "CompressedFiles",
    label=None,
    style="invis",
)
dot.edge(
    "CSDatabase",
    "JoinOutput",
    label="Join (sorted hash-join)",
    color="#d9534f",
)
dot.edge(
    "InMemoryTables",
    "CompressedFiles",
    label="RLE runs",
    style="dotted",
    color="#8a6d3b",
)
dot.edge(
    "InMemoryTables",
    "JoinOutput",
    label="joined keys",
    style="dotted",
    color="#8a6d3b",
)

# External sort & retrieve
dot.edge(
    "CSDatabase",
    "TempSortFiles",
    label="ExternSort\n(multi-way merge)",
    style="solid",
    color="#d9534f",
)
dot.edge(
    "TempSortFiles",
    "InMemoryTables",
    label="load sorted data",
    style="dotted",
    color="#8a6d3b",
)
dot.edge(
    "InMemoryTables",
    "JoinOutput",
    label="retrieve (binary search)",
    style="dotted",
    color="#8a6d3b",
)

# Mark sorted flag concept
dot.node(
    "IsSorted",
    "IsSorted flag\n(marks sorted tables)",
    **style_note,
)
dot.edge(
    "InMemoryTables",
    "IsSorted",
    label="updated after sort",
    style="dashed",
    color="#5bc0de",
)

# Known rough edges annotation
dot.node(
    "RoughEdges",
    "Known rough edges:\nSelect/Insert/Delete stubs;\nretrieve arg parse bug;\nCompress 0-run bug;\nJoin offset bug",
    **style_note,
)

# Legend / scope note
dot.node(
    "Legend",
    "Legend:\nblue = interface/queue path\nred = storage execution\ndotted = storage engine internals\ndashed = compile/execute handoff",
    **style_note,
)

# Position nodes roughly to avoid overlap
pos = {
    "DBInterface": (0, 4),
    "DBCompiler": (0, 2.2),
    "DBBase": (-1.2, 2.2),
    "DBEngine": (0, 0.6),
    "CSDatabase": (1.6, 0.6),
    "TransactionPool": (0, -0.6),
    "DBBridge": (1.6, -0.6),
    "DBCProxy": (-1.6, 1.4),
    "TableFiles": (-1.6, 0.6),
    "InMemoryTables": (-1.6, -0.6),
    "CompressedFiles": (-2.8, -0.6),
    "JoinOutput": (-2.8, -1.8),
    "TempSortFiles": (2.8, 1.2),
    "IsSorted": (2.8, 0.2),
    "RoughEdges": (2.8, -1.6),
    "Legend": (4.2, 0.4),
}
for name, (x, y) in pos.items():
    if name in dot.body:
        pass
    dot.node(name, None, x=x, y=y)

# Hide the invisible helper edges
dot.body["digraph"]["node"] = None
dot.body["graph"] = {
    "rankdir": "LR",
    "splines": "true",
    "nodesep": 0.6,
    "ranksep": 0.8,
    "bgcolor": "white",
    "fontname": "Helvetica",
}

# Fix: remove the invis edges we added earlier (they were added as real edges)
# Instead, rebuild cleanly below.

# Clean rebuild: create a fresh graph to avoid clutter from helper edges
dot = graphviz.Digraph(
    comment="CStoreDBMS Query Pipeline & Storage Engine",
    format="svg",
    engine="dot",
)
dot.attr(rankdir="LR", splines="true", nodesep="0.6", ranksep="0.8",
        bgcolor="white", fontname="Helvetica")

style_frontend = {
    "fillcolor": "#dbe9f6",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
    "fontsize": 12,
}
style_engine = {
    "fillcolor": "#e2efda",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
    "fontsize": 12,
}
style_pool = {
    "fillcolor": "#fff2cc",
    "shape": "box",
    "style": "rounded,filled",
    "fontname": "Helvetica",
    "fontsize": 12,
}
style_data = {
    "fillcolor": "#f4b183",
    "shape": "cylinder",
    "style": "filled",
    "fontname": "Helvetica",
    "fontsize": 11,
}
style_note = {
    "fillcolor": "white",
    "shape": "note",
    "style": "filled",
    "fontname": "Helvetica",
    "fontsize": 10,
}

# Layer boxes
dot.node("LayerFrontend", "Client / REPL", shape="box", style="dashed", fillcolor="white", fontsize=10)
dot.node("LayerCompiler", "DBCompiler", shape="box", style="dashed", fillcolor="white", fontsize=10)
dot.node("LayerEngine", "DBEngine", shape="box", style="dashed", fillcolor="white", fontsize=10)
dot.node("LayerStorage", "Storage Files", shape="box", style="dashed", fillcolor="white", fontsize=10)

# Frontend nodes
dot.node(
    "DBInterface", "DBInterface\n(DBController,\nDBConnectionPool)", **style_frontend)
dot.node(
    "CSDatabase", "CSDatabase\n(opCode dispatch)", **style_engine)
dot.node(
    "DBBridge", "DBBridge\n(bridge)", **style_pool)
dot.node(
    "DBCProxy", "DBCProxy\n(intermediate\nsemantic result)", **style_note)

# Compiler nodes
dot.node(
    "Lexer", "Lexer\n(tokenizer,\nToken stream)", **style_frontend)
dot.node(
    "Parser", "Parser\n(LL(1), 71x36\nparse table)", **style_frontend)
dot.node(
    "IPile", "IPile\n(tree-walker Mise)", **style_frontend)

# Engine / storage nodes
dot.node(
    "DBEngine", "DBEngine\n(FileManager,\nTableManager,\nDBAllocator)", **style_engine)
dot.node(
    "FileManager", "FileManager\n(page-based files,\n4KB pages)", **style_data)
dot.node(
    "TableManager", "TableManager\n(singleton,\nmetadata registry)", **style_data)
dot.node(
    "DBAllocator", "DBAllocator\n(named block pool)", **style_data)
dot.node(
    "InMemoryTables", "In-Memory Tables\n(pageBuf, pagePtr)", **style_data)
dot.node(
    "TempSortFiles", "temp_exSort*\nrun files", **style_data)
dot.node(
    "CompressedFiles", "Compressed Files\n(RLE pairs)", **style_data)
dot.node(
    "JoinOutput", "joined_orderkey.db\njoined_custkey.db", **style_data)

# Pool / concurrency
dot.node(
    "TransactionPool", "DBConnectionPool\n(4 worker threads)", **style_pool)

# Rough edges
dot.node(
    "RoughEdges",
    "Rough edges:\nSelect/Insert/Delete stubs;\nretrieve parse bug;\nCompress 0-run bug;\nJoin offset bug",
    **style_note)

# Legend
dot.node(
    "Legend",
    "Legend:\nblue = interface / conn pool\nred = storage ops\ndashed = internals\nnote = annotations",
    **style_note)

# Edges: layering
dot.edge("LayerFrontend", "DBInterface")
dot.edge("LayerFrontend", "TransactionPool")
dot.edge("LayerCompiler", "Lexer")
dot.edge("LayerCompiler", "Parser")
dot.edge("LayerCompiler", "IPile")
dot.edge("LayerCompiler", "DBCProxy")
dot.edge("LayerEngine", "DBEngine")
dot.edge("LayerEngine", "FileManager")
dot.edge("LayerEngine", "TableManager")
dot.edge("LayerEngine", "DBAllocator")
dot.edge("LayerStorage", "InMemoryTables")
dot.edge("LayerStorage", "TempSortFiles")
dot.edge("LayerStorage", "CompressedFiles")
dot.edge("LayerStorage", "JoinOutput")

# Frontend -> compiler
dot.edge("DBInterface", "Lexer", color="#5bc0de", label="issues SQL")
dot.edge("Lexer", "Parser", color="#5bc0de", label="tokens")
dot.edge("Parser", "IPile", color="#5bc0de", label="AST")
dot.edge("IPile", "DBCProxy", color="#5bc0de", label="semantic")

# IProxy dispatch to engine
dot.edge("DBCProxy", "CSDatabase", color="#5bc0de", label="dispatch")
dot.edge("DBInterface", "CSDatabase", color="#5bc0de", label="executes")
dot.edge("CSDatabase", "DBEngine", color="#5bc0de", label="calls")

# Bridge / pool
dot.edge("DBInterface", "TransactionPool", color="#5bc0de", label="REPL")
dot.edge("TransactionPool", "DBBridge", color="#5bc0de", label="queue")
dot.edge("DBBridge", "CSDatabase", color="#5bc0de", label="bridge")

# Storage internals
dot.edge("DBEngine", "FileManager", color="#8a6d3b", style="dotted")
dot.edge("DBEngine", "TableManager", color="#8a6d3b", style="dotted")
dot.edge("DBEngine", "DBAllocator", color="#8a6d3b", style="dotted")

# Execution flow from CSDatabase to storage ops
dot.edge("CSDatabase", "FileManager", color="#d9534f", label="load/retrieve")
dot.edge("CSDatabase", "TempSortFiles", color="#d9534f", label="ExternSort")
dot.edge("CSDatabase", "CompressedFiles", color="#d9534f", label="Compress")
dot.edge("CSDatabase", "JoinOutput", color="#d9534f", label="Join")

# Storage data flow
dot.edge("FileManager", "InMemoryTables", color="#8a6d3b", style="dotted", label="pages")
dot.edge("DBAllocator", "InMemoryTables", color="#8a6d3b", style="dotted", label="pool")
dot.edge("TableManager", "InMemoryTables", color="#8a6d3b", style="dotted", label="metadata")
dot.edge("InMemoryTables", "CompressedFiles", color="#8a6d3b", style="dotted", label="RLE runs")
dot.edge("InMemoryTables", "JoinOutput", color="#8a6d3b", style="dotted", label="keys")
dot.edge("TempSortFiles", "InMemoryTables", color="#8a6d3b", style="dotted", label="merged")

# Rough edges / legend
dot.edge("RoughEdges", "Lexer", style="invis")

# Render
dot.render("cstore_dbsimple", cleanup=False)
print("Diagram written to cstore_dbsimple.svg / .png")