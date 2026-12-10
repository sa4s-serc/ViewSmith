from diagrams import CL, Cloud, Database, Router, Server, Address, Square
from diagrams.generic import Generic
from diagrams.programming import Contract
from diagrams.onprem import ABI
from diagrams.onprem import L2
from diagrams.onprem import Singleton
from diagrams.onprem import Queue
from diagrams.onprem import Layer
from diagrams.onprem import Firewall
import os

# Define styles and metadata interpretation
# style: box_and_arrows
# part: Entire System
# na: layered (Data, Business Logic, Periphery)
# functional_suitability: security (RBAC, Pausability)

# Create the diagram object
diagram = CL("Opium Protocol v2 Architecture", "Decentralized Synthetic Derivatives Trading",
             fontsize=14, bgcolor="#f0f0f0")

# --- Layer 1: Infrastructure & Data (External) ---
# L2 Network
l2_node = L2(label="L2 Network\n(Arbitrum/Polygon)", fill="#e0f7fa", strokecolor="#006064", penwidth=3)
l2_node.add_text("EVM Compatible\n(L2 Solution)")

# External Oracles (Data Layer)
oracle_node = Address(label="External Oracle\n(Chainlink/Pyth)", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
oracle_node.add_text("Price Feeds\n(Multi-Source)")

# --- Layer 2: Infrastructure & Data (Internal) ---
# Hardhat & Deployment Infrastructure
hardhat_node = Square(label="Hardhat Network\n(Testnet/Mainnet)", fill="#e1bee7", strokecolor="#8e24aa", penwidth=2)
hardhat_node.add_text("Deployment \nEnvironment")

# --- Layer 3: Core Contracts (Business Logic) ---
# Core Logic Layer
proxy_factory_node = Contract(label="OpiumProxyFactory.sol\n\nDynamic ERC-20 Deployment", fill="#bbdefb", strokecolor="#1976d2", penwidth=3)
proxy_factory_node.add_text("Deterministic\nAddress Gen")

core_node = Contract(label="Core.sol\n\nSynthetic Derivatives Engine", fill="#c8e6c9", strokecolor="#388e3c", penwidth=3)
core_node.add_text("Create/Mint\nExecute/Redeem")

opium_proxy_factory_node = Contract(label="OpiumProxyFactory.sol\n\nMinimal Proxy Pattern", fill="#bbdefb", strokecolor="#1976d2", penwidth=2)

# Data Aggregators
oracle_aggregator_node = Contract(label="OracleAggregator.sol\n\nCaching Layer", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
synthetic_aggregator_node = Contract(label="SyntheticAggregator.sol\n\nMargin/Execution Cache", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)

# Token Implementation
position_token_node = Contract(label="OpiumPositionToken.sol\n\nDynamic ERC-20 (Long/Short)", fill="#fff3e0", strokecolor="#ef6c00", penwidth=2)

# --- Layer 4: Governance & Configuration ---
# Registry & Roles
registry_node = Contract(label="Registry.sol\n\nCentral Config Hub", fill="#f3e5f5", strokecolor="#7b1fa2", penwidth=3)
registry_node.add_text("OpenZeppelin\nAccessControl")
registry_node.add_text("Roles: GUARDIAN,\nWHITELISTER,\nCORE_CONFIG")

# --- Layer 5: Libraries & Helpers ---
# Periphery Layer
lib_derivative_node = Contract(label="LibDerivative.sol\n\nStructs & Validation", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_calculator_node = Contract(label="LibCalculator.sol\n\nHigh-Precision Math", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_position_node = Contract(label="LibPosition.sol\n\nAddress Prediction", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
token_spender_node = Contract(label="TokenSpender.sol\n\nWhitelisted Spender", fill="#eceff1", strokecolor="#607d8b", penwidth=2)

# --- Layer 6: Infrastructure & Deployment (Scripts) ---
# Deployment Scripts
deploy_node = Square(label="deploy/ Scripts\n(TypeScript)", fill="#ffccbc", strokecolor="#bf360c", penwidth=2)
deploy_node.add_text("hardhat-deploy\nhardhat-upgrades")

# --- Connectors & Relationships ---
# Oracle Data Flow
diagram.add(oracle_node, hardhat_node, style="none")
diagram.add(oracle_aggregator_node, oracle_node, style="dashed", direction="right")
diagram.add(oracle_aggregator_node, core_node, style="dashed", direction="right", label="Price Data")

# Proxy Pattern Logic
diagram.add(proxy_factory_node, l2_node, style="dashed", direction="right", label="Deploy ERC-20")
diagram.add(proxy_factory_node, core_node, style="dashed", direction="right", label="Implementation Slot")
diagram.add(opium_proxy_factory_node, core_node, style="solid", direction="right", label="Transparent Proxy")

# Core Business Logic
diagram.add(core_node, registry_node, style="dashed", direction="right", label="Config Params")
diagram.add(core_node, oracle_aggregator_node, style="dashed", direction="right", label="Fetch Price")
diagram.add(core_node, synthetic_aggregator_node, style="dashed", direction="right", label="Margin Calc")

# Token Creation Flow
diagram.add(core_node, position_token_node, style="solid", direction="right", label="Mint Long/Short")
diagram.add(position_token_node, position_token_node, style="dotted", direction="down", label="Deterministic Address")

# P2P Vault Logic
diagram.add(core_node, position_token_node, style="solid", direction="right", label="P2P Vault\nCollateral")

# Security Measures (Pausability)
diagram.add(registry_node, core_node, style="dashed", direction="right", label="Pause Creation/Execution")
diagram.add(registry_node, core_node, style="dashed", direction="right", label="Pause Redemption")

# Role-Based Access Control
diagram.add(registry_node, registry_node, style="dashed", direction="down", label="Role Checks\n(GUARDIAN, etc.)")

# Libraries Usage
diagram.add(lib_derivative_node, core_node, style="dashed", direction="right", label="Derivative Logic")
diagram.add(lib_calculator_node, core_node, style="dashed", direction="right", label="Fee Calc")
diagram.add(lib_position_node, position_token_node, style="dashed", direction="right", label="Address Gen")

# Token Spender Integration
diagram.add(token_spender_node, core_node, style="dashed", direction="right", label="Withdraw Tokens")

# Deployment Connection
diagram.add(deploy_node, l2_node, style="dashed", direction="right", label="Deploy to L2")
diagram.add(deploy_node, registry_node, style="dashed", direction="right", label="Deploy Registry")

# Add Legend
legend = CL("Legend", "Architecture Components", fontsize=14, bgcolor="#ffffff")
legend.add(oracle_node, label="Data Layer", style="fill")
legend.add(core_node, label="Business Logic", style="fill")
legend.add(registry_node, label="Governance", style="fill")
legend.add(proxy_factory_node, label="Infrastructure", style="fill")
legend.add(lib_calculator_node, label="Libraries", style="fill")
legend.add(deploy_node, label="Deployment", style="fill")
diagram.add(legend, position=(-0.5, -1.5))

# Save the diagram
os.makedirs("diagrams/opium_v2", exist_ok=True)
diagram.save("./diagrams/opium_v2/opium_protocol_v2_architecture.png")