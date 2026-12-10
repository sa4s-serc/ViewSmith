from diagrams import Cloud, Box, Actor, Database, Server, Contract, Function, DataStore
from diagrams.generic import Generic
import os

# Define diagram title and description
diagram = Generic("Opium Protocol v2 Architecture\nSynthetic Derivatives Trading",
                 "Modular DeFi Exchange Layer",
                 fontsize=14,
                 bgcolor="#f5f5f5",
                 title_fontsize="16")

# --- Layer 1: External Oracles (Data Layer) ---
# External Oracle Sources
oracle_sources = Database(label="External Oracles\n(Chainlink/Pyth)", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
oracle_sources.add_text("Price Feeds\n(Multi-Source)")

# Caching Layer
oracle_aggregator = Contract(label="OracleAggregator.sol\n\nCaching Layer", fill="#fff9c4", strokecolor="#fbc02d", penwidth=2)
oracle_aggregator.add_text("Store & Serve Cached\nPrice Data\n(Prevents Gas Overhead)")

# --- Layer 2: Governance & Infrastructure (Registry) ---
# Central Configuration Hub
registry = Contract(label="Registry.sol\n\nCentral Config Hub", fill="#f3e5f5", strokecolor="#7b1fa2", penwidth=3)
registry.add_text("OpenZeppelin AccessControl")
registry.add_text("Roles: GUARDIAN, WHITELISTER, PAUSER")
registry.add_text("Pausability: Global & Partial")

# --- Layer 3: Core Business Logic (Contracts) ---
# Main Engine
core_contract = Contract(label="Core.sol\n\nSynthetic Derivatives Engine", fill="#c8e6c9", strokecolor="#388e3c", penwidth=3)
core_contract.add_text("Create / Mint / Execute")
core_contract.add_text("Redeem / Cancel")
core_contract.add_text("P2P Vault Manager")

# Proxy Factory & Pattern
proxy_factory = Contract(label="OpiumProxyFactory.sol\n\nDynamic ERC-20 Deployment", fill="#bbdefb", strokecolor="#1976d2", penwidth=2)
proxy_factory.add_text("Deterministic Address Gen")
proxy_factory.add_text("Two-Step: Deploy -> Mint")

minimal_proxy = Box(label="Minimal Proxy\n(EIP-1967/Transparent)", fill="#bbdefb", strokecolor="#1976d2", penwidth=1)

# Dynamic Token
position_token = Contract(label="OpiumPositionToken.sol\n\nDynamic ERC-20 (Long/Short)", fill="#fff3e0", strokecolor="#ef6c00", penwidth=2)
position_token.add_text("Runtime Name/Symbol")
position_token.add_text("P2P Vault Collateral")

# --- Layer 4: Helpers & Libraries (Periphery) ---
# Derivative Logic
lib_derivative = Contract(label="LibDerivative.sol\n\nStructs & Validation", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_derivative.add_text("Synthetic ID Logic")
lib_derivative.add_text("Payout Ratios")

# Math & Utilities
lib_calculator = Contract(label="LibCalculator.sol\n\nHigh-Precision Math", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_calculator.add_text("mulWithPrecisionFactor")
lib_calculator.add_text("Fee Calculations")

lib_position = Contract(label="LibPosition.sol\n\nAddress Prediction", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
lib_position.add_text("Deterministic Address")
lib_position.add_text("Position Data")

token_spender = Contract(label="TokenSpender.sol\n\nWhitelisted Spender", fill="#eceff1", strokecolor="#607d8b", penwidth=2)
token_spender.add_text("Gas Optimized Withdrawals")
token_spender.add_text("Treasury Access")

# --- Layer 5: Infrastructure & Deployment ---
# Deployment Scripts
deploy_scripts = Box(label="Deployment Infrastructure", fill="#ffccbc", strokecolor="#bf360c", penwidth=2)
deploy_scripts.add_text("hardhat-deploy")
deploy_scripts.add_text("hardhat-upgrades")
deploy_scripts.add_text("TypeScript Scripts")

# Environment Context
hardhat_env = Box(label="Hardhat Network\n(Testnet/Mainnet)", fill="#e1bee7", strokecolor="#8e24aa", penwidth=2)
hardhat_env.add_text("RPC Endpoints")
hardhat_env.add_text("Private Keys")

# Documentation
docs_folder = Box(label="Documentation", fill="#ffffff", strokecolor="#9e9e9e", penwidth=2)
docs_folder.add_text("acl.specs.md")
docs_folder.add_text("security.md")
docs_folder.add_text("upgrades.md")

# --- Connectors & Relationships ---

# 1. Data Flow: Oracles -> Aggregators
diagram.add(oracle_sources, oracle_aggregator, style="dashed", direction="right", label="Price Data Fetch")

# 2. Data Flow: Aggregators -> Core
diagram.add(oracle_aggregator, core_contract, style="dashed", direction="right", label="Price Feed")

# 3. Proxy Pattern: Factory -> Token
diagram.add(proxy_factory, position_token, style="solid", direction="right", label="Deploy ERC-20")

# 4. Proxy Pattern: Core -> Proxy
diagram.add(core_contract, minimal_proxy, style="dashed", direction="down", label="Transparent Proxy\n(EIP-1967)")

# 5. Core Interaction with Libraries
diagram.add(core_contract, lib_derivative, style="dashed", direction="right", label="Derivative Logic")
diagram.add(core_contract, lib_calculator, style="dashed", direction="right", label="Fee Calculations")
diagram.add(core_contract, token_spender, style="dashed", direction="right", label="Token Withdrawals")

# 6. Position Token Relies on Helpers
diagram.add(position_token, lib_position, style="dashed", direction="right", label="Address Prediction")

# 7. Core <-> Registry (Config & Safety)
diagram.add(core_contract, registry, style="dashed", direction="right", label="Read Config\n(Fees, Caps)")
diagram.add(registry, core_contract, style="dashed", direction="right", label="Pause\n(Create/Mint/Exec)")

# 8. Deployment Flow
diagram.add(deploy_scripts, hardhat_env, style="solid", direction="right", label="Deploy to Network")
diagram.add(deploy_scripts, registry, style="solid", direction="right", label="Deploy Registry")
diagram.add(deploy_scripts, core_contract, style="solid", direction="right", label="Deploy Core\n(Proxy)")

# 9. Documentation Link
diagram.add(docs_folder, registry, style="dashed", direction="down", label="References\n(ACL, Security)")

# 10. P2P Vault Isolation Note
vault_isolation = Box(label="P2P Vault Isolation", fill="#fff3e0", strokecolor="#ef6c00", penwidth=2)
vault_isolation.add_text("Segregated Collateral\nPer Derivative Pair")
diagram.add(vault_isolation, core_contract, style="dashed", direction="down", label="Collateral Storage")

# --- Legend ---
legend = Generic("Legend", "Components", fontsize=12, bgcolor="#ffffff")
legend.add(oracle_sources, label="Data Layer", style="fill", fill="#fff9c4")
legend.add(registry, label="Governance", style="fill", fill="#f3e5f5")
legend.add(core_contract, label="Business Logic", style="fill", fill="#c8e6c9")
legend.add(proxy_factory, label="Proxy Pattern", style="fill", fill="#bbdefb")
legend.add(deploy_scripts, label="Deployment", style="fill", fill="#ffccbc")
legend.add(vault_isolation, label="P2P Vault", style="fill", fill="#fff3e0")
diagram.add(legend, position=(-0.5, -1.5))

# Save the diagram
os.makedirs("diagrams/opium_v2", exist_ok=True)
diagram.save("./diagrams/opium_v2/opium_protocol_v2_architecture.png")