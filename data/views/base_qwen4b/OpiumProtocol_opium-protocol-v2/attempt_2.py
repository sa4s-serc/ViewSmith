from diagrams import Cloud, Square, Box, Actor, Database, Server
from diagrams.generic import Generic
from diagrams.programming import Contract
from diagrams.onprem import L2
import os

# Define styles and metadata interpretation
# style: box_and_arrows
# part: Entire System
# na: layered (Data, Business Logic, Periphery)
# functional_suitability: security (RBAC, Pausability)

# Create the diagram object
diagram = Generic("Opium Protocol v2 Architecture", "Synthetic Derivatives Trading",
             fontsize=14, bgcolor="#f0f0f0")

# --- Layer 1: External Data Layer (Oracles) ---
# External Oracles (Data Layer)
oracle_node = Database(label="External Oracle\n(Chainlink/Pyth)", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
oracle_node.add_text("Price Feeds\n(Multi-Source)")

# Oracle Aggregator (Caching Layer)
oracle_aggregator_node = Contract(label="OracleAggregator.sol\n\nCaching Layer", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
oracle_aggregator_node.add_text("Store & Serve Cached\nPrice Data")

# Synthetic Aggregator
synthetic_aggregator_node = Contract(label="SyntheticAggregator.sol\n\nMargin/Execution Cache", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
synthetic_aggregator_node.add_text("Store Margin &\nCommissions")

# --- Layer 2: Infrastructure & Governance (Registry) ---
# Registry & Roles (Governance Hub)
registry_node = Contract(label="Registry.sol\n\nCentral Config Hub", fill="#f3e5f5", strokecolor="#7b1fa2", penwidth=3)
registry_node.add_text("OpenZeppelin AccessControl")
registry_node.add_text("Roles: GUARDIAN,\nWHITELISTER,\nPAUSER")

# --- Layer 3: Core Business Logic (Contracts) ---
# Core Logic Layer
core_node = Contract(label="Core.sol\n\nSynthetic Derivatives Engine", fill="#c8e6c9", strokecolor="#388e3c", penwidth=3)
core_node.add_text("Create / Mint /\nExecute / Redeem")

# Proxy Pattern
proxy_factory_node = Contract(label="OpiumProxyFactory.sol\n\nDynamic ERC-20 Deployment", fill="#bbdefb", strokecolor="#1976d2", penwidth=2)
proxy_factory_node.add_text("Deterministic\nAddress Gen\n(Two-Step: Create->Mint)")

opium_proxy_factory_node = Contract(label="Minimal Proxy Pattern\n(EIP-1967)", fill="#bbdefb", strokecolor="#1976d2", penwidth=1)

# Token Implementation
position_token_node = Contract(label="OpiumPositionToken.sol\n\nDynamic ERC-20 (Long/Short)", fill="#fff3e0", strokecolor="#ef6c00", penwidth=2)
position_token_node.add_text("Runtime Name/Symbol\nP2P Vault Collateral")

# --- Layer 4: Libraries & Helpers (Periphery) ---
# Libraries Usage
lib_derivative_node = Contract(label="LibDerivative.sol\n\nStructs & Validation", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_calculator_node = Contract(label="LibCalculator.sol\n\nHigh-Precision Math", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_position_node = Contract(label="LibPosition.sol\n\nAddress Prediction", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
token_spender_node = Contract(label="TokenSpender.sol\n\nWhitelisted Spender", fill="#eceff1", strokecolor="#607d8b", penwidth=2)

# --- Layer 5: Deployment & Scripts (Infrastructure) ---
# Deployment Scripts
deploy_node = Square(label="deploy/ Scripts\n(TypeScript)", fill="#ffccbc", strokecolor="#bf360c", penwidth=2)
deploy_node.add_text("hardhat-deploy\nhardhat-upgrades")

# Hardhat Network (Testnet/Mainnet)
hardhat_node = Square(label="Hardhat Network\n(Testnet/Mainnet)", fill="#e1bee7", strokecolor="#8e24aa", penwidth=2)
hardhat_node.add_text("Deployment \nEnvironment")

# --- Connectors & Relationships ---

# 1. Data Layer Flow
# Oracles feed into Aggregators
diagram.add(oracle_node, oracle_aggregator_node, style="dashed", direction="right", label="Price Data Fetch")
diagram.add(oracle_node, synthetic_aggregator_node, style="dashed", direction="right", label="Margin Data Fetch")

# Aggregators feed into Core
diagram.add(oracle_aggregator_node, core_node, style="dashed", direction="right", label="Price Feed")
diagram.add(synthetic_aggregator_node, core_node, style="dashed", direction="right", label="Margin/Comms")

# 2. Proxy Pattern Logic
# Proxy Factory deploys tokens
diagram.add(proxy_factory_node, position_token_node, style="solid", direction="right", label="Deploy ERC-20")

# Core uses Proxy
diagram.add(core_node, opium_proxy_factory_node, style="dashed", direction="down", label="Transparent Proxy\n(EIP-1967)")

# 3. Core to Registry (Config & Safety)
# Core reads config
diagram.add(core_node, registry_node, style="dashed", direction="right", label="Read Config\n(Fees, Caps)")

# Registry can pause Core
diagram.add(registry_node, core_node, style="dashed", direction="right", label="Pause\n(Create/Mint/Exec)")

# 4. Libraries Integration
# Libraries assist Core
diagram.add(lib_derivative_node, core_node, style="dashed", direction="right", label="Derivative Logic")
diagram.add(lib_calculator_node, core_node, style="dashed", direction="right", label="Fee Calculations")
diagram.add(lib_position_node, position_token_node, style="dashed", direction="right", label="Address Gen")
diagram.add(token_spender_node, core_node, style="dashed", direction="right", label="Token Withdrawals")

# 5. Deployment Flow
# Scripts deploy to Hardhat and Mainnet
diagram.add(deploy_node, hardhat_node, style="solid", direction="right", label="Deploy to Testnet")
diagram.add(deploy_node, registry_node, style="solid", direction="right", label="Deploy Registry")
diagram.add(deploy_node, core_node, style="solid", direction="right", label="Deploy Core\n(Proxy)")

# 6. Security Note (P2P Vaults)
# Visual indicator for P2P Vault isolation
vault_note = Box(label="P2P Vault Isolation", fill="#fff3e0", strokecolor="#ef6c00", penwidth=2)
vault_note.add_text("Segregated Collateral\nPer Derivative Pair")
diagram.add(vault_note, position_token_node, style="dashed", direction="down", label="Collateral Storage")

# Add Legend
legend = Generic("Legend", "Components", fontsize=12, bgcolor="#ffffff")
legend.add(oracle_node, label="Data Layer", style="fill", fill="#fff9c4")
legend.add(registry_node, label="Governance", style="fill", fill="#f3e5f5")
legend.add(core_node, label="Business Logic", style="fill", fill="#c8e6c9")
legend.add(proxy_factory_node, label="Proxy Pattern", style="fill", fill="#bbdefb")
legend.add(vault_note, label="P2P Vault", style="fill", fill="#fff3e0")
diagram.add(legend, position=(-0.5, -1.5))

# Save the diagram
os.makedirs("diagrams/opium_v2", exist_ok=True)
diagram.save("./diagrams/opium_v2/opium_protocol_v2_architecture.png")