from diagrams import Graph, Cluster, EdgeStyle
from diagrams.programming.framework import NextJs
from diagrams.programming.language import Solidity
from diagrams.onprem.storage import IPFS
from diagrams.onprem.network import Ethereum
from diagrams.onprem.network import Infura
from diagrams.onprem.storage import S3

# Create a directed graph for the architectural view
G = Graph("Nishu0_anime_nft_marketplace Architecture", direction="TB", node_shape="box", node_fontsize=10)

# Define Styles
smart_contract_style = dict(shape="box", style="filled", fillcolor="#ffcccb", penwidth=2)
ipfs_style = dict(shape="box", style="filled", fillcolor="#e6e6fa", penwidth=2)
frontend_style = dict(shape="box", style="filled", fillcolor="#87CEEB", penwidth=2)
backend_style = dict(shape="box", style="filled", fillcolor="#90EE90", penwidth=2)
data_store_style = dict(shape="box", style="filled", fillcolor="#FFA07A", penwidth=2)
ui_style = dict(shape="box", style="filled", fillcolor="#FFFFFF", penwidth=1)

# Define Nodes
# Frontend Layer
frontend_app = NextJs("Next.js Frontend (Pages Router)", style=frontend_style)
nft_context = Cluster("Frontend Logic", "NFTContext.js", style=frontend_style)
create_nft_page = Cluster("Minting UI", "create-nft.js", style=frontend_style)
search_page = Cluster("Discovery & Search", "search.js", style=frontend_style)
user_dashboard = Cluster("User Dashboards", ["my-nfts.js", "created-nfts.js"], style=frontend_style)

# Smart Contract Layer
smart_contract = Solidity("NFTMarketplace.sol", style=smart_contract_style)

# Storage Layers
ipfs_gateway = Cluster("Off-Chain Storage (IPFS)", ["Infura Gateway", "Media Assets", "Metadata JSON"], style=ipfs_style)
ipfs_upload = Cluster("Upload Component", "create-nft.js (IPFS Logic)", style=frontend_style)
on_chain_storage = Cluster("On-Chain Data (Ethereum)", ["State Variables", "Events", "Ownership", "Price"], style=data_store_style)
testnet_env = Ethereum("Mumbai Testnet", style=data_store_style)

# Connections & Interactions

# 1. Frontend -> State Management
frontend_app -> nft_context
search_page -> nft_context
user_dashboard -> nft_context

# 2. Frontend -> Smart Contract (Buy/Resell)
nft_context -> smart_contract
nft_context == smart_contract  # Bidirectional communication for state updates

# 3. Smart Contract -> On-Chain Data / Testnet
smart_contract -> on_chain_storage
smart_contract -> testnet_env

# 4. Smart Contract -> On-Chain Data (State Management)
on_chain_storage -> smart_contract

# 5. Frontend -> Smart Contract (Minting)
frontend_app -> create_nft_page
create_nft_page -> smart_contract  # Trigger createToken

# 6. Smart Contract -> IPFS (Metadata Retrieval)
smart_contract -> ipfs_gateway
on_chain_storage -> ipfs_gateway

# 7. Frontend -> IPFS (Upload)
create_nft_page -> ipfs_upload
ipfs_upload -> ipfs_gateway

# 8. Search Logic to Context
search_page -> nft_context

# Styling the graph globally to ensure consistency
G.style = dict(node_fontsize=10, label_fontsize=10)

# Render the graph
G.render("nishu0_anime_nft_diagram")