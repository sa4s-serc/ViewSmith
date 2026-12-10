import graphviz as graphviz
from graphviz import Digraph

# Create a new graph
graph = Digraph(comment="Opium Protocol v2 Architecture", format='png')

# Define node styles
graph.attr(rankdir='TB', size='14,16', dpi='150')
graph.attr('node', shape='box', style='rounded,filled', fontname='Helvetica Neue', fontsize='10')

# Color palette
COLORS = {
    'primary': '#2F4B7C',    # Governance/Registry
    'secondary': '#E8A33D',  # Core
    'security': '#C0392B',   # Security layer
    'storage': '#2E86C1',    # Position & Factory
    'helper': '#7FB069',     # Helpers
    'chain': '#5DADE2',      # Chains
    'actor': '#F39C12',      # Users
    'oracle': '#8E44AD'     # Oracle
}

# Helper function to create nodes
def add_node(graph, name, label, color, shape='box', style='rounded,filled'):
    return graph.node(name, label,
                      fillcolor=color,
                      shape=shape,
                      style=style,
                      fontname='Helvetica Neue',
                      fontsize='10')

# === GOVERNANCE HUB ===
registry = add_node(graph, 'Registry', 'Registry\n(Source of Truth)\n\n• Protocol parameters\n• Role-based access (~18 roles)\n• Partial pausability\n• DAO governance', COLORS['primary'])

# === CORE MARKET CONTROLLER ===
core = add_node(graph, 'Core', 'Core.sol — Market Controller\n\n• create / createAndMint\n• mint / redeem / execute / cancel\n• claimReserves\n• Pull-based consumption\n• P2P vault accounting\n• Two-layer fee model', COLORS['secondary'])

# === SECURITY LAYER ===
oracle_agg = add_node(graph, 'OracleAggregator', 'OracleAggregator\n\n• One-shot cache by (oracleId, timestamp)\n• Single callback per oracle\n• Defeats post-creation manipulation', COLORS['security'])
synthetic_agg = add_node(graph, 'SyntheticAggregator', 'SyntheticAggregator\n\n• Caches derivative metadata\n• Keyed by derivativeHash\n• Initializes ticker on first use', COLORS['security'])

# === TOKEN SPENDER ===
token_spender = add_node(graph, 'TokenSpender', 'TokenSpender\n\n• Whitelisted transferFrom proxy\n• WHITELISTER_ROLE gated', COLORS['secondary'])

# === POSITION & FACTORY LAYER ===
factory = add_node(graph, 'OpiumProxyFactory', 'OpiumProxyFactory\n\n• CREATE2 deterministic deployment\n• Factory-only mint/burn\n• Position token pairs (LONG/SHORT)', COLORS['storage'])
position_token = add_node(graph, 'OpiumPositionToken', 'OpiumPositionToken\n\n• Upgradeable ERC20Permit\n• getPositionTokenData()\n• Metadata incl. expiry', COLORS['storage'])

# === HELPERS ===
payout_helper = add_node(graph, 'PayoutHelper', 'PayoutHelper\n\n• Gross payout interpolation\n• Net payout after fees', COLORS['helper'])
balance_helper = add_node(graph, 'BalanceHelper', 'BalanceHelper\n\n• Settlement math utilities', COLORS['helper'])
position_lens = add_node(graph, 'OnChainPositionsLens', 'OnChainPositionsLens\n\n• Read-only view peripheral', COLORS['helper'])

# === ACTORS ===
trader = add_node(graph, 'Trader', 'Trader\n\n• Creates derivatives\n• Mints/settles positions', COLORS['actor'], style='rounded')
oracle = add_node(graph, 'ExternalOracles', 'External Oracles\n\n• Provide market data\n• Trigger callbacks', COLORS['oracle'], shape='ellipse')

# === CHAINS ===
chain_mainnet = add_node(graph, 'Ethereum Mainnet', 'Ethereum Mainnet', COLORS['chain'], shape='cylinder')
chain_polygon = add_node(graph, 'Polygon', 'Polygon', COLORS['chain'], shape='cylinder')
chain_arbitrum = add_node(graph, 'Arbitrum', 'Arbitrum', COLORS['chain'], shape='cylinder')

# === GOVERNANCE ROLES ===
governance = add_node(graph, 'Governance', 'Governance Hub\n\n• 18 role-setters (RL1-RL18)\n• DAO / Governor\n• Partial pause roles', COLORS['primary'])

# === CONNECTORS ===
# Registry -> Core (pull-based reads)
graph.edge(registry, core, label='reads', color='#2F4B7C', fontsize='9', penwidth='1.5')

# Core -> OracleAggregator (pull-based data)
graph.edge(core, oracle_agg, label='fetch price\n(pull-based)', color='#C0392B', fontsize='9', penwidth='1.5')

# Core -> SyntheticAggregator
graph.edge(core, synthetic_agg, label='fetch metadata', color='#C0392B', fontsize='9', penwidth='1.5')

# Core -> TokenSpender
graph.edge(core, token_spender, label='whitelisted transferFrom', color='#E8A33D', fontsize='9', penwidth='1.2')

# Registry -> TokenSpender (whitelist)
graph.edge(registry, token_spender, style='dashed', label='whitelist', color='#2F4B7C', fontsize='9')

# Core -> OpiumProxyFactory (create positions)
graph.edge(core, factory, label='create positions\nvia CREATE2', color='#E8A33D', fontsize='9', penwidth='1.5')

# Factory -> PositionToken (deploys)
graph.edge(factory, position_token, label='deploys', color='#2E86C1', fontsize='9', penwidth='1.5')

# Core -> PositionToken (mint/burn)
graph.edge(core, position_token, label='mint/burn', color='#E8A33D', fontsize='9', penwidth='1.2')

# TokenSpender -> PositionToken (vault transfers)
graph.edge(token_spender, position_token, label='transfer', color='#E8A33D', fontsize='9', penwidth='1.2')

# PayoutHelper -> Core
graph.edge(payout_helper, core, label='payout math', color='#7FB069', fontsize='9', style='dashed', penwidth='1.2')

# BalanceHelper -> Core
graph.edge(balance_helper, core, label='balance checks', color='#7FB069', fontsize='9', style='dashed', penwidth='1.2')

# PositionLens -> PositionToken (reads)
graph.edge(position_lens, position_token, label='read view', color='#7FB069', fontsize='9', style='dashed', penwidth='1.2')

# Oracle -> OracleAggregator
graph.edge(oracle, oracle_agg, label='callback', color='#8E44AD', fontsize='9', penwidth='1.5', style='dashed')

# Trader -> Core (interaction)
graph.edge(trader, core, label='interact', color='#F39C12', fontsize='9', penwidth='2')

# Governance -> Registry (manages)
graph.edge(governance, registry, label='governs\n(18 roles)', color='#2F4B7C', fontsize='9', penwidth='1.5')

# Chains -> Registry (deployment)
graph.edge(chain_mainnet, registry, label='deploy', style='dotted', color='#5DADE2', fontsize='8')
graph.edge(chain_polygon, registry, label='deploy', style='dotted', color='#5DADE2', fontsize='8')
graph.edge(chain_arbitrum, registry, label='deploy', style='dotted', color='#5DADE2', fontsize='8')

# Legend
with graph.subgraph(name='cluster_legend') as legend:
    legend.attr(label='Legend', style='rounded', color='gray', fillcolor='#F8F8F8')
    legend.node('legend1', 'Governance/Registry', fillcolor=COLORS['primary'], shape='box', style='rounded')
    legend.node('legend2', 'Core / Market', fillcolor=COLORS['secondary'], shape='box', style='rounded')
    legend.node('legend3', 'Security Layer', fillcolor=COLORS['security'], shape='box', style='rounded')
    legend.node('legend4', 'Position & Factory', fillcolor=COLORS['storage'], shape='box', style='rounded')
    legend.node('legend5', 'Helpers', fillcolor=COLORS['helper'], shape='box', style='rounded')
    legend.edge('legend1', 'legend2', color='#2F4B7C', style='dashed')
    legend.edge('legend2', 'legend3', color='#C0392B', style='dashed')
    legend.edge('legend3', 'legend4', color='#C0392B', style='dashed')
    legend.edge('legend4', 'legend5', color='#2E86C1', style='dashed')

# Save the graph
graph.render('opium_protocol_v2_architecture', cleanup=True)
print("Diagram generated: opium_protocol_v2_architecture.png")