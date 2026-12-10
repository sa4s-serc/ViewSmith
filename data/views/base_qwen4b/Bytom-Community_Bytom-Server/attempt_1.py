import graphviz
from graphviz import Digraph

# Create a directed graph
dot = Digraph('Bytom_Server_Architecture')

# Define styles for different layers
dot.attr('node', shape='box', style='solid', fillcolor='lightblue', penwidth=2)
dot.attr('edge', penwidth=2)

# Define subgraphs for architectural layers
dot.subgraph('cluster_core') {
    dot.attr('label', 'Core Engine (Go)', style='filled', fillcolor='lightgreen')
    
    # Blockchain Consensus & Mining
    dot.node('consensus', 'Consensus Algorithm', style='filled', fillcolor='lightyellow')
    dot.node('vm', 'Virtual Machine (VM)', style='filled', fillcolor='lightyellow')
    dot.node('mining', 'Mining Infrastructure', style='filled', fillcolor='lightyellow')
    dot.node('tx_builder', 'Transaction Builder', style='filled', fillcolor='lightyellow')
    
    # Networking
    dot.node('p2p_reactor', 'P2P Reactor', style='filled', fillcolor='lightyellow')
    dot.node('gRPC', 'gRPC Transport', style='filled', fillcolor='lightyellow')
    
    # Data Persistence
    dot.node('leveldb', 'LevelDB Storage', style='filled', fillcolor='lightyellow')
    dot.node('chaincache', 'Chain Cache', shape='ellipse', style='filled', fillcolor='lightyellow')
}

dot.subgraph('cluster_protocol') {
    dot.attr('label', 'Protocol Layer', style='filled', fillcolor='lightgreen')
    
    dot.node('protocol_val', 'Protocol Validation', style='filled', fillcolor='lightyellow')
    dot.node('tx_pool', 'Mempool Management', style='filled', fillcolor='lightyellow')
    dot.node('network_sync', 'Network Synchronization', style='filled', fillcolor='lightyellow')
    dot.node('trust_banscore', 'Trust Scoring', style='filled', fillcolor='lightyellow')
}

dot.subgraph('cluster_infra') {
    dot.attr('label', 'Infrastructure & Cloud', style='filled', fillcolor='lightgreen')
    
    dot.node('gcp_trace', 'Cloud Trace (GCP)', shape='ellipse', style='filled', fillcolor='lightyellow')
    dot.node('gcp_spanner', 'Cloud Spanner', shape='ellipse', style='filled', fillcolor='lightyellow')
    dot.node('hsm_pseudo', 'HSM Abstraction', style='filled', fillcolor='lightyellow')
    dot.node('proto_schema', 'Protobuf Schemas', style='filled', fillcolor='lightyellow')
}

dot.subgraph('cluster_app') {
    dot.attr('label', 'Application Layer', style='filled', fillcolor='lightgreen')
    
    dot.node('api_rpc', 'JSON-RPC API', style='filled', fillcolor='lightyellow')
    dot.node('wallet_sdk', 'Wallet SDKs', style='filled', fillcolor='lightyellow')
    dot.node('account_mgr', 'Account Manager', style='filled', fillcolor='lightyellow')
}

# Define relationships

# Core Engine to Protocol Layer
dot.edge('consensus', 'protocol_val', label='Validates against')
dot.edge('vm', 'protocol_val', label='Executes rules')
dot.edge('tx_builder', 'tx_pool', label='Proposes to')
dot.edge('p2p_reactor', 'network_sync', label='Broadcasts')
dot.edge('gRPC', 'network_sync', label='Internal Comms')

# Core Engine to Infrastructure
dot.edge('leveldb', 'chaincache', label='Persists to')
dot.edge('chaincache', 'leveldb', label='Reads from')
dot.edge('hsm_pseudo', 'consensus', label='Signs Transactions')
dot.edge('proto_schema', 'tx_builder', label='Defines Structure')

# Protocol Layer to Application
dot.edge('protocol_val', 'api_rpc', label='Enforces Rules on')
dot.edge('network_sync', 'p2p_reactor', label='Fetches from')
dot.edge('tx_pool', 'tx_builder', label='Selects for')

# Infrastructure to Application (Backend)
dot.edge('gcp_trace', 'consensus', label='Monitors Performance')
dot.edge('gcp_spanner', 'network_sync', label='Stores Metadata')
dot.edge('gcp_trace', 'api_rpc', label='Logs Operations')
dot.edge('hsm_pseudo', 'wallet_sdk', label='Secure Signing')
dot.edge('hsm_pseudo', 'api_rpc', label='Secure Signing')

# Additional Security
dot.edge('hsm_pseudo', 'hsm_pseudo', label='Simulated for Dev')

dot.render('bytom_arch', view='png')