import graphviz

# Bytom-Server Architecture Diagram
# Layered design: Client → API/RPC → Storage → Protocol Core → VM → Networking

dot = graphviz.Digraph("Bytom-Server-Architecture", format="png")
dot.attr(
    rankdir="TB",
    bgcolor="#f8f9fa",
    fontname="Helvetica",
    fontsize="12",
    margin="0.5,0.5",
    nodesep="0.4",
    ranksep="0.7",
)

# Node style helper
def add_node(name, label, fillcolor, shape="box", style="", fontsize="11"):
    dot.node(
        name,
        label=label,
        shape=shape,
        style=style,
        fillcolor=fillcolor,
        fontname="Helvetica",
        fontsize=fontsize,
        margin="0.18,0.12",
    )

# Layer background swimlanes (rendered as invisible containers via clusters)
cluster_client = dot.subgraph(name="cluster_client").invisible()
cluster_api = dot.subgraph(name="cluster_api").invisible()
cluster_storage = dot.subgraph(name="cluster_storage").invisible()
cluster_core = dot.subgraph(name="cluster_core").invisible()
cluster_vm = dot.subgraph(name="cluster_vm").invisible()
cluster_net = dot.subgraph(name="cluster_net").invisible()

cluster_client.attr(label="Client Layer", style="rounded", fillcolor="#e8f0fe", color="#4a90e2", fontsize="13", fontname="Helvetica")
cluster_api.attr(label="API / RPC Layer", style="rounded", fillcolor="#e8f0fe", color="#4a90e2", fontsize="13", fontname="Helvetica")
cluster_storage.attr(label="Storage / Persistence", style="rounded", fillcolor="#e8f0fe", color="#4a90e2", fontsize="13", fontname="Helvetica")
cluster_core.attr(label="Protocol Core", style="rounded", fillcolor="#e8f0fe", color="#4a90e2", fontsize="13", fontname="Helvetica")
cluster_vm.attr(label="Virtual Machine", style="rounded", fillcolor="#e8f0fe", color="#4a90e2", fontsize="13", fontname="Helvetica")
cluster_net.attr(label="Networking (P2P / Sync)", style="rounded", fillcolor="#e8f0fe", color="#4a90e2", fontsize="13", fontname="Helvetica")

# Client binaries
add_node("client", "Bytom CLI\nrpc/api/cmd binaries", "#d4edda", fontsize="11")
add_node("wallet", "Wallet (annotated UTXO)\naccount/builder.go", "#d4edda", fontsize="11")

# API / RPC layer
add_node("rpc_grpc", "gRPC API\nrpc.proto → :9888/:9889", "#fff3cd", fontsize="11")
add_node("http_rest", "HTTP/JSON-RPC REST\napi/ (~30 endpoints)", "#fff3cd", fontsize="11")
add_node("sdk", "Client SDKs\nGo / Java / Python / Android", "#fff3cd", fontsize="11")

# Storage layer
add_node("leveldb", "LevelDB\n(database/leveldb/)", "#f8d7da", fontsize="11")
add_node("xorm", "XORM SQL Archive\n(db/ → MySQL)", "#f8d7da", fontsize="11")
add_node("utxo_view", "UTXO Views\ncache-aside + singleflight", "#f8d7da", fontsize="11")

# Protocol core
add_node("blockchain", "Blockchain\n(coinbase, txs, index)", "#d1ecf1", fontsize="11")
add_node("txbuilder", "Transaction Builder\nwitness components", "#d1ecf1", fontsize="11")
add_node("validation", "Validation\n(protocol/validation/)", "#d1ecf1", fontsize="11")
add_node("consensus", "Consensus & Mining\ndifficulty, SegWit, tensority PoW", "#d1ecf1", fontsize="11")

# VM layer
add_node("vm", "Bytom VM (protocol/vm/)\nstack-machine bytecode interpreter", "#d4edda", fontsize="11")
add_node("crypto", "Cryptography\nEd25519, secp256k1, scrypt, SHA3", "#d4edda", fontsize="11")

# Networking layer
add_node("p2p", "P2P Networking\np2p/ (reactor pattern, 64-bit channels)", "#cce5ff", fontsize="11")
add_node("netsync", "Synchronization\nnetsync/ (header-first, batches)", "#cce5ff", fontsize="11")
add_node("pex_upnp", "PEX + UPnP\ntrust scoring, SSDP", "#cce5ff", fontsize="11")

# Key custody
add_node("pseudohsm", "Key Custody\npseudohsm/ (AES-CTR + HMAC)", "#fff3cd", fontsize="11")

# Client layer
client = dot.subgraph(name="client_subgraph", directory=False)
client.node("client", label="Bytom CLI\nrpc/api/cmd binaries")
client.node("wallet", label="Wallet (annotated UTXO)\naccount/builder.go")

# Edges: Client → API
dot.edge("client", "rpc_grpc", label="invoke", style="dashed", color="#4a90e2")
dot.edge("wallet", "http_rest", label="wallet ops", style="dashed", color="#4a90e2")
dot.edge("sdk", "http_rest", label="SDK calls", style="dashed", color="#4a90e2")

# API → Storage
dot.edge("rpc_grpc", "http_rest", label="gateway", style="solid", color="#fd7e14")
dot.edge("http_rest", "leveldb", label="read/write", style="solid", color="#fd7e14")
dot.edge("http_rest", "xorm", label="archive", style="dashed", color="#fd7e14")
dot.edge("xorm", "utxo_view", label="sync2db", style="dashed", color="#fd7e14")

# API/RPC → Protocol core
dot.edge("rpc_grpc", "txbuilder", label="submit tx", style="solid", color="#fd7e14")
dot.edge("http_rest", "validation", label="validate", style="solid", color="#fd7e14")

# Core → VM
dot.edge("txbuilder", "vm", label="verify", style="solid", color="#2e7d32")
dot.edge("validation", "vm", label="execute", style="solid", color="#2e7d32")
dot.edge("vm", "crypto", label="sha/sign", style="solid", color="#2e7d32")

# Core → Storage
dot.edge("blockchain", "leveldb", label="persist", style="solid", color="#2e7d32")
dot.edge("utxo_view", "leveldb", label="cache", style="dashed", color="#2e7d32")

# Core → Consensus / Mining
dot.edge("txbuilder", "consensus", label="build", style="solid", color="#2e7d32")
dot.edge("consensus", "blockchain", label="append", style="solid", color="#2e7d32")

# API ↔ Consensus
dot.edge("rpc_grpc", "consensus", label="mine/submit", style="dashed", color="#fd7e14")

# Core → Networking
dot.edge("p2p", "blockchain", label="fetch", style="solid", color="#1565c0")
dot.edge("netsync", "blockchain", label="sync", style="solid", color="#1565c0")
dot.edge("p2p", "pex_upnp", label="PEX/UPnP", style="dashed", color="#1565c0")

# Mining → Storage
dot.edge("consensus", "leveldb", label="save", style="dashed", color="#2e7d32")

# Key custody
dot.edge("pseudohsm", "txbuilder", label="sign", style="dashed", color="#c62828")

# Render
dot.render(filename="bytom_server_architecture", cleanup=True)
print("Diagram rendered: bytom_server_architecture.png")