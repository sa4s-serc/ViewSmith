from diagrams import Graph, Cluster, EdgeStyle
from diagrams.programming.framework import NextJs
from diagrams.programming.language import Solidity
from diagrams.onprem.storage import IPFS
from diagrams.onprem.network import Ethereum
from diagrams.onprem.storage import S3
from diagrams.programming.flowchart import InputOutput, Output
from diagrams.onprem.vcs import Git

# Create a directed graph for the architectural view
G = Graph("Nishu0_anime_nft_marketplace Architecture", direction="LR", node_shape="box", node_fontsize=12)

# Define Styles
frontend_style = dict(shape="box", style="filled", fillcolor="#87CEEB", penwidth=2, fontcolor="black")
smart_contract_style = dict(shape="box", style="filled", fillcolor="#ffcccb", penwidth=2, fontcolor="black")
storage_style = dict(shape="box", style="filled", fillcolor="#e6e6fa", penwidth=2, fontcolor="black")
network_style = dict(shape="box", style="filled", fillcolor="#32CD32", penwidth=2, fontcolor="black")
core_layer_style = dict(shape="box", style="filled", fillcolor="#FFA07A", penwidth=2, fontcolor="black")

# Define Nodes

# 1. User & Git Layer
git_repo = Cluster("Git Repository", ["contracts/", "context/", "pages/"], style=network_style)
user_client = InputOutput("User (Wallet)", style=frontend_style)

# 2. Frontend Layer (Next.js)
next_app = NextJs("Nishu0 Anime NFT Marketplace (Next.js)", style=frontend_style)
nft_context = Cluster("State Management", "NFTContext.js", style=frontend_style)
create_nft_page = Cluster("Minting UI", "create-nft.js", style=frontend_style)
search_page = Cluster("Discovery & Search", "search.js", style=frontend_style)
dashboard = Cluster("User Dashboards", ["my-nfts.js", "created-nfts.js"], style=frontend_style)

# 3. Core Logic & Contracts Layer
smart_contract = Solidity("NFTMarketplace.sol", style=smart_contract_style)
ipfs_gateway = Cluster("IPFS Gateway", ["Infura", "Media Assets", "Metadata JSON"], style=storage_style)
mumbai_testnet = Cluster("Mumbai Testnet", "Blockchain Nodes", style=network_style)
hardhat_config = Cluster("Dev Environment", "hardhat.config.js", style=network_style)

# 4. Data & Storage
on_chain_data = Cluster("On-Chain Storage", ["Ownership", "Transaction Logs", "Price", "ID Mapping"], style=core_layer_style)

# Connections & Interactions

# 1. User interacts with Git and Frontend
git_repo -> next_app
user_client -> next_app

# 2. Frontend Components & State Management
search_page -> nft_context
dashboard -> nft_context
create_nft_page -> nft_context
next_app -> nft_context

# 3. Frontend (Context) <-> Smart Contract
nft_context -> smart_contract
smart_contract -> nft_context

# 4. Smart Contract -> On-Chain Data
smart_contract -> on_chain_data
on_chain_data -> smart_contract

# 5. Smart Contract <-> IPFS (Hybrid Storage)
smart_contract -> ipfs_gateway
ipfs_gateway -> smart_contract

# 6. Smart Contract -> Testnet
smart_contract -> mumbai_testnet

# 7. Dev Environment Configuration
hardhat_config -> smart_contract
hardhat_config -> mumbai_testnet

# 8. Git to Contract (Deployment)
git_repo -> smart_contract

# Styling the graph globally to ensure consistency
G.style = dict(node_fontsize=10, label_fontsize=10)

# Render the graph
G.render("nishu0_anime_nft_marketplace")