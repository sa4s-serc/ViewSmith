from diagrams import Diagram, Cluster
from diagrams.programming.language import Solidity
from diagrams.onprem.security import Vault, Firewall
from diagrams.onprem.network import Oracle, Web3
from diagrams.onprem.database import Storage
from diagrams.generic import Token
from diagrams.onprem.dns import Resolver
from diagrams.generic.os import Linux
from diagrams.onprem.iac import Create2, Script
from diagrams.programming.framework import Factory

with Diagram("Opium Protocol v2 Architecture", show=False):
    with Cluster("Layer 4: Governance & Configuration"):
        registry = Solidity("Registry") << Firewall()
        registry_notes = registry + "Granular Pausing\nRBAC\nParams Control"

    with Cluster("Layer 3: Core Logic & Lifecycle"):
        core = Solidity("Core Contract") << Firewall()
        core_notes = core + "Lifecycle Mgmt\nP2P Vault\nReserve Mgmt\nExecution"
        
        token_spender = Solidity("TokenSpender") << Vault()
        spender_notes = token_spender + "Centralized Vault\nAnti-Reentrancy"

    with Cluster("Layer 2: Position Representation"):
        proxy_factory = Factory("OpiumProxyFactory") << Create2()
        pos_token = Token("OpiumPositionToken")
        
        factory_notes = proxy_factory + "Deterministic (CREATE2)\nLONG/SHORT Pairing"
        token_notes = pos_token + "ERC20\nImmutable Metadata"

    with Cluster("Layer 1: Data Aggregation"):
        oracle_agg = Oracle("OracleAggregator")
        synth_agg = Resolver("SyntheticAggregator")
        web3_layer = Web3("External Oracles")
        
        oracle_notes = oracle_agg + "Price Feed Cache\nHistorical Data"
        synth_notes = synth_agg + "SyntheticId Logic Cache\nRead-Once Security"

    # Connections: User Interaction
    user = Linux("User/Frontend")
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
    core >> web3_layer : "Settle via External Logic"

    # Metadata/Annotations
    core_notes += "\nMarket Neutral Redemptions"
    pos_token << "Double-Position Pattern"
    
    # Styling
    registry << Firewall()
    core << Firewall()
    proxy_factory << Create2()
    oracle_agg << Oracle()
    synth_agg << Resolver()

    registry_notes += "\nSingle Source of Truth"
    factory_notes += "\nDeterministic Identity"
    core_notes += "\nAtomic Transactions"
    synth_notes += "\nCaching as Security"

    save_as="opium_protocol_v2_view.png"