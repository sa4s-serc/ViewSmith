from diagrams import Cluster, Graph
from diagrams.aws.blockchain import Blockchain
from diagrams.programming.framework import NextJs
from diagrams.programming.language import Solidity
from diagrams.onprem.storage import IPFS
from diagrams.onprem.network import Infura
from diagrams.onprem.network import Ethereum
from diagrams.gis.server import IPFS as IPFSGateway

# Create a directed graph for the architectural view
G = Graph("Nishu0_anime_nft_marketplace Architecture", direction="TB")

# Define Nodes
frontend_app = NextJs("Next.js Frontend (Pages Router)")
nft_context = Cluster("Frontend Logic", "NFTContext.js")
smart_contract = Solidity("NFTMarketplace.sol", style="filled", fillcolor="#f0e68c")
ipfs_storage = IPFS("IPFS Gateway (Infura)", shape="box", style="filled", fillcolor="#e6e6fa")
on_chain_data = Blockchain("Ethereum Chain (Mumbai Testnet)", shape="diamond", style="filled", fillcolor="#ffcccb")
user_profile = Cluster("User Dashboards", "my-nfts.js", "created-nfts.js")
ipfs_upload = Cluster("Media Upload", "create-nft.js")

# Define Connections
# Main flow: Frontend -> Context -> Contract
frontend_app -> nft_context
nft_context -> smart_contract
smart_contract -> on_chain_data

# Frontend -> IPFS
frontend_app -> ipfs_upload
ipfs_upload -> ipfs_storage

# Contract <-> On-Chain Data
smart_contract -> on_chain_data
on_chain_data -> smart_contract

# Context <-> User Dashboards
nft_context -> user_profile
user_profile -> nft_context

# On-Chain Data <-> IPFS Gateway (Metadata Retrieval)
on_chain_data -> IPFSGateway
IPFSGateway -> smart_contract

# Display the graph
G.render("nft_marketplace_diagram")