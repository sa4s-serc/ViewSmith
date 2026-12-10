import graphviz
from graphviz import Digraph

# Create the main diagram
dot = Digraph(
    name="ae-prediction-cards",
    format="png",
    graph_attr={
        "rankdir": "LR",
        "bgcolor": "white",
        "fontname": "Helvetica",
        "node": {"shape": "box", "style": "rounded,filled", "margin": "0.15"},
        "sink": {"shape": "box", "style": "rounded,filled"},
    },
    node_attr={
        "fontname": "Helvetica",
        "fontsize": "10",
    },
    edge_attr={
        "fontname": "Helvetica",
        "fontsize": "9",
    },
)

# Layer 1: Smart Contract Layer
contract = dot.node(
    "contract",
    label="Smart Contract Layer\nPredictionCards.aes\n(CREATED → ACTIVE → CLOSED → ORACLE_PROCESSED)",
    fillcolor="#2E75B6",
    fontcolor="white",
    shape="box",
)
contract_state = dot.node(
    "contract_state",
    label="State Machine\nrent • deposit • claim\nNFT ownership • hodl time",
    fillcolor="#DDEBF7",
    shape="note",
)

# Layer 2: Oracle Layer
oracle_service = dot.node(
    "oracle_service",
    label="Oracle Layer\nQuarkus Service\n(ChainInteraction.java)",
    fillcolor="#548235",
    fontcolor="white",
)
coin_gecko = dot.node(
    "coin_gecko",
    label="CoinGecko API\n(price fetch)",
    fillcolor="#B4C7E7",
)
oracle_query = dot.node(
    "oracle_query",
    label="Scheduled queries\noracle_query_interval",
    fillcolor="#E2EFDA",
    shape="note",
)

# Layer 3: Processing Layer
process_service = dot.node(
    "process_service",
    label="Processing Layer\nSpring Boot Service\n(askOracle() / processOracleResponse())",
    fillcolor="#BF8F00",
    fontcolor="white",
)
aens = dot.node(
    "aens",
    label="AENS Pointer\n(predictioncards.chain)\ndeployment discovery",
    fillcolor="#FFF2CC",
    shape="note",
)
circuit_breaker = dot.node(
    "circuit_breaker",
    label="Circuit-breaker / retry\nnum_trials_default=60",
    fillcolor="#FCE4D6",
    shape="note",
)

# Layer 4: Client Layer
frontend = dot.node(
    "frontend",
    label="Client Layer\nReact/TypeScript SPA\n(EventDashboard • EventDetails • PredictionDetails • NewEventForm)",
    fillcolor="#7030A0",
    fontcolor="white",
)
wallet = dot.node(
    "wallet",
    label="Superhero Wallet\n(@aeternity/aepp-sdk)",
    fillcolor="#C5E0B4",
)
config = dot.node(
    "config",
    label="Shared .env Config\nbase_url • compiler_url • network • target_vm\nabi_version",
    fillcolor="#D9D9D9",
    shape="note",
)

# Add layer containers using subgraphs
with dot.subgraph(name="cluster_contract") as c:
    c.attr(label="Smart Contract Layer", style="rounded", color="#2E75B6", fontcolor="#2E75B6")
    c.node("contract")
    c.node("contract_state")

with dot.subgraph(name="cluster_oracle") as o:
    o.attr(label="Oracle Layer", style="rounded", color="#548235", fontcolor="#548235")
    o.node("oracle_service")
    o.node("coin_gecko")
    o.node("oracle_query")

with dot.subgraph(name="cluster_process") as p:
    p.attr(label="Processing Layer", style="rounded", color="#BF8F00", fontcolor="#BF8F00")
    p.node("process_service")
    p.node("aens")
    p.node("circuit_breaker")

with dot.subgraph(name="cluster_client") as cl:
    cl.attr(label="Client Layer", style="rounded", color="#7030A0", fontcolor="#7030A0")
    cl.node("frontend")
    cl.node("wallet")

# Cross-layer interactions
dot.edge("frontend", "contract", label="reads via read-only\nentrypoints", color="#7030A0", style="dashed")
dot.edge("process_service", "oracle_service", label="askOracle() → ask_for_winning_option()", color="#BF8F00", style="bold")
dot.edge("oracle_service", "coin_gecko", label="fetch price (higher/lower_or_equal)", color="#548235", style="dashed")
dot.edge("process_service", "contract", label="deploy / interface (contraect-maven-plugin)\nprocessOracleResponse() → claim / win resolution", color="#BF8F00", style="bold")
dot.edge("oracle_service", "contract", label="oracle registration / extension\nquery responses → process_oracle_response", color="#548235", style="dashed")
dot.edge("frontend", "process_service", label="user actions\n(API calls)", color="#7030A0", style="dotted")
dot.edge("aens", "contract", label="resolve contract address", color="#BF8F00", style="dotted")
dot.edge("config", "process_service", label="shared config", color="#D9D9D9", style="dotted")
dot.edge("config", "oracle_service", label="shared config", color="#D9D9D9", style="dotted")
dot.edge("config", "frontend", label="REACT_APP_NODE_URL", color="#D9D9D9", style="dotted")
dot.edge("wallet", "frontend", label="wallet integration", color="#7030A0", style="dashed")
dot.edge("contract", "contract_state", label="state machine", color="#2E75B6", style="dotted", constraint="false")
dot.edge("oracle_query", "oracle_service", label="schedules", color="#548235", style="dotted")
dot.edge("circuit_breaker", "process_service", label="protects", color="#BF8F00", style="dotted")

# Legend
with dot.subgraph(name="cluster_legend") as lg:
    lg.attr(label="Legend", style="rounded", color="#808080", fontcolor="#404040")
    lg.node("legend1", label="Solid edge  =  primary interaction", shape="box", fillcolor="white")
    lg.node("legend2", label="Dashed edge  =  asynchronous / external call", shape="box", fillcolor="white")
    lg.node("legend3", label="Dotted edge  =  configuration / discovery", shape="box", fillcolor="white")
    lg.node("legend4", label="Note  =  behavior / annotation", shape="note", fillcolor="white")

dot.render("ae-prediction-cards", cleanup=True)
print("Diagram generated: ae-prediction-cards.png")