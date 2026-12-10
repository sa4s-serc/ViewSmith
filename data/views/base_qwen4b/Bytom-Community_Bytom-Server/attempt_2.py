import graphviz
from graphviz import Digraph

def generate_bytom_architecture():
    # Create a directed graph
    dot = Digraph('Bytom_Server_Architecture', format='png')
    
    # Set global attributes
    dot.attr('node', shape='box', style='rounded', fontsize=10, fontname='DejaVu Sans')
    dot.attr('edge', style='solid', fontsize=8)
    dot.attr('graph', rankdir='TB', pad='0.5')

    # Define subgraphs for architectural layers

    # 1. Core Engine Layer (Go)
    core_layer = dot.subgraph('cluster_core')
    core_layer.attr('label', 'Core Engine (Go)', style='rounded', color='blue', fillcolor='lightblue')
    core_layer.attr('node', shape='box', style='rounded', fillcolor='white')
    
    core_layer.node('vm', 'Virtual Machine (VM)\n(Tensority/SegWit)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    core_layer.node('consensus', 'Consensus Algorithm\n(Tensority/PoW)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    core_layer.node('tx_builder', 'Transaction Builder', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    core_layer.node('miner', 'Mining Infrastructure\n(CPU/GPU)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    core_layer.node('crypto', 'Cryptography\n(Ed25519/SCRYPT)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)

    # 2. Networking Layer
    net_layer = dot.subgraph('cluster_net')
    net_layer.attr('label', 'Networking Layer', style='rounded', color='green', fillcolor='lightgreen')
    net_layer.attr('node', shape='box', style='rounded', fillcolor='white')
    
    net_layer.node('p2p_reactor', 'P2P Reactor\n(Protocol/Reactor)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    net_layer.node('gRPC', 'gRPC Transport', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    net_layer.node('trust_score', 'Trust Scoring\n(BanList)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)

    # 3. Protocol & Data Layer
    proto_layer = dot.subgraph('cluster_proto')
    proto_layer.attr('label', 'Protocol & Data Layer', style='rounded', color='orange', fillcolor='lightyellow')
    proto_layer.attr('node', shape='box', style='rounded', fillcolor='white')
    
    proto_layer.node('leveldb', 'LevelDB Storage\n(UTXO/Blocks)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    proto_layer.node('chain_cache', 'Chain Cache\n(In-Memory)', shape='ellipse', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    proto_layer.node('tx_pool', 'Mempool Manager', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    proto_layer.node('proto_schema', 'Protobuf Schemas', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)

    # 4. Application Layer
    app_layer = dot.subgraph('cluster_app')
    app_layer.attr('label', 'Application Layer', style='rounded', color='purple', fillcolor='lightpink')
    app_layer.attr('node', shape='box', style='rounded', fillcolor='white')
    
    app_layer.node('api_rpc', 'JSON-RPC API', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    app_layer.node('wallet', 'Wallet System\n(SDKs)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    app_layer.node('account_mgr', 'Account Manager', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)

    # 5. Infrastructure & Cloud (GCP)
    infra_layer = dot.subgraph('cluster_infra')
    infra_layer.attr('label', 'Cloud Infrastructure (GCP)', style='rounded', color='gray', fillcolor='lightgray')
    infra_layer.attr('node', shape='box', style='rounded', fillcolor='white')
    
    infra_layer.node('gcp_trace', 'Cloud Trace\n(Monitoring)', shape='box', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    infra_layer.node('gcp_spanner', 'Cloud Spanner\n(Analytics)', shape='box', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    infra_layer.node('gcp_dlp', 'DLP Service\n(Privacy)', shape='box', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)

    # Add Validation Layer (Internal Component)
    val_layer = dot.subgraph('cluster_val')
    val_layer.attr('label', 'Validation & Verification', style='rounded', color='red', fillcolor='lightcoral')
    val_layer.attr('node', shape='box', style='rounded', fillcolor='white')
    
    val_layer.node('protocol_valid', 'Protocol Validation\n(Rules/Scripts)', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)
    val_layer.node('hsm_pseudo', 'HSM Abstraction\n(Security)', shape='ellipse', style='filled', fillcolor='lightyellow', fontname='DejaVu Sans', fontsize=10)

    # Define relationships (Edges)

    # Core Engine to Protocol
    dot.edge('vm', 'protocol_valid', label='Executes', pensize=1.5)
    dot.edge('consensus', 'protocol_valid', label='Validates', pensize=1.5)
    dot.edge('tx_builder', 'tx_pool', label='Proposes', pensize=1.5)
    dot.edge('miner', 'tx_builder', label='Proposes', pensize=1.5)

    # Networking Layer
    dot.edge('p2p_reactor', 'network_sync', label='Orchestrates', pensize=1.5)
    dot.edge('trust_score', 'p2p_reactor', label='Filters Peers', pensize=1.5)
    dot.edge('gRPC', 'p2p_reactor', label='Internal Comm', pensize=1.5)

    # Protocol & Data
    dot.edge('leveldb', 'chain_cache', label='Persists To', pensize=1.5)
    dot.edge('chain_cache', 'leveldb', label='Reads From', pensize=1.5)
    dot.edge('tx_pool', 'leveldb', label='Indices To', pensize=1.5)
    dot.edge('proto_schema', 'leveldb', label='Defines Schema', pensize=1.5)

    # Application Layer
    dot.edge('api_rpc', 'wallet', label='Signs Trans', pensize=1.5)
    dot.edge('account_mgr', 'wallet', label='Manages', pensize=1.5)
    dot.edge('api_rpc', 'protocol_valid', label='Enforces Rules', pensize=1.5)

    # Validation & Security
    dot.edge('hsm_pseudo', 'crypto', label='Signs Keys', pensize=1.5)
    dot.edge('hsm_pseudo', 'wallet', label='Secure Signing', pensize=1.5)
    dot.edge('protocol_valid', 'crypto', label='Verifies', pensize=1.5)

    # Infrastructure & Cloud
    dot.edge('gcp_trace', 'p2p_reactor', label='Monitors', pensize=1.0)
    dot.edge('gcp_spanner', 'leveldb', label='Analytics', pensize=1.0)
    dot.edge('gcp_dlp', 'api_rpc', label='Scans', pensize=1.0)
    dot.edge('gcp_trace', 'api_rpc', label='Logs', pensize=1.0)

    # Render the diagram
    dot.render('bytom_architecture_view', view='png', cleanup=True)

if __name__ == '__main__':
    generate_bytom_architecture()