from diagrams import Diagram, Cluster
from diagrams.programming.language import Solidity
from diagrams.onprem.security import Firewall
from diagrams.onprem.network import Oracle
from diagrams.onprem.database import Storage, Database
from diagrams.generic import Token
from diagrams.onprem.iac import Terraform
from diagrams.onprem.web import WebService
from diagrams.onprem.queue import Kafka
from diagrams.onprem.analytics import Prometheus
from diagrams.programming.framework import Flask
from diagrams.generic import Server

# Styling options
with Diagram("Opium Protocol v2 Architecture", show=False, direction="TB"):
    # Layer 4: Governance
    with Cluster("Layer 4: Governance & Configuration", fillcolor="lightblue", style="filled"):
        registry = Solidity("Registry")
        registry_notes = registry + "<b>Granular Pausing</b><br><b>RBAC</b><br><b>Param Control</b><br><i>Single Source of Truth</i>"
        registry << Firewall()

    # Layer 3: Core Logic
    with Cluster("Layer 3: Core Logic & Lifecycle", fillcolor="lightgreen", style="filled"):
        core = Solidity("Core Contract")
        core_notes = core + "<b>Lifecycle Mgmt</b><br><b>P2P Vault</b><br><b>Reserve Mgmt</b><br><b>Execution</b><br><i>Atomic Transactions</i><br><i>Market Neutral</i>"
        core << Firewall()

        token_spender = Solidity("TokenSpender")
        spender_notes = token_spender + "<b>Centralized Vault</b><br><b>Anti-Reentrancy</b>"
        token_spender << Storage()

    # Layer 2: Position Representation
    with Cluster("Layer 2: Position Representation", fillcolor="lightyellow", style="filled"):
        proxy_factory = Solidity("OpiumProxyFactory")
        factory_notes = proxy_factory + "<b>Deterministic (CREATE2)</b><br><b>LONG/SHORT Pairing</i>"
        proxy_factory << Terraform()

        pos_token = Token("OpiumPositionToken")
        token_notes = pos_token + "<b>ERC20</b><br><b>Immutable Metadata</b><br><i>Double-Position Pattern</i>"

    # Layer 1: Data Aggregation
    with Cluster("Layer 1: Data Aggregation", fillcolor="lightgray", style="filled"):
        oracle_agg = Oracle("OracleAggregator")
        oracle_notes = oracle_agg + "<b>Price Feed Cache</b><br><b>Historical Data</b>"
        oracle_agg << Oracle()

        synth_agg = Database("SyntheticAggregator")
        synth_notes = synth_agg + "<b>SyntheticId Logic Cache</b><br><b>Read-Once Security</b>"
        synth_agg << Database()

        external_oracle = WebService("External Oracles") << WebService()

    # User Layer
    user = Server("User/Frontend") << Flask()

    # Connections: User Interaction
    user >> proxy_factory : "Deploy via CREATE2 (Predictable)"
    user >> core : "Create/Mint/Execute/Redeem"
    user >> token_spender : "Deposit Assets (Safe)"

    # Internal Component Flows
    registry >> core : "ACL & Config"
    registry >> proxy_factory : "Register Factory"
    registry >> token_spender : "Register Spender"
    registry >> oracle_agg : "Update Params"
    registry >> synth_agg : "Register Logic"
    
    core >> proxy_factory : "Deploy Positions (if needed)"
    core >> pos_token : "Mint/Burn Shares"
    core >> token_spender : "Claim Assets (Atomic)"
    core >> oracle_agg : "Query Historical Price"
    core >> synth_agg : "Query Math Logic"
    core >> external_oracle : "Settle via External Logic"

    # Styling & Notes
    registry_notes += "\nGranular Pausing\nRBAC\nParams Control\nSingle Source of Truth"
    core_notes += "\nLifecycle Mgmt\nP2P Vault\nReserve Mgmt\nExecution\nMarket Neutral Redemptions\nAtomic Transactions"
    factory_notes += "\nDeterministic Identity"
    synth_notes += "\nCaching as Security"

    save_as="opium_protocol_v2_architecture.png"