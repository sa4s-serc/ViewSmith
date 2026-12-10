from diagrams import Diagram, Cluster
from diagrams.programming.framework import NextJs
from diagrams.onprem.database import MongoDB
from diagrams.blockchain.solidity import Solidity
from diagrams.onprem.cloud import IPFS
from diagrams.onprem.network import Infura, API
from diagrams.generic.device import Mobile, Desktop
from diagrams.generic.misc import User, Wallet
from diagrams.programming.language import JavaScript
from diagrams.generic.web import Browser
from diagrams.generic.computer import Server
from diagrams.generic.os import Linux
from diagrams.generic.file import Folder
from diagrams.onprem.iac import Hardhat
from diagrams.onprem.queue import RabbitMQ

with Diagram("Anime NFT Marketplace Architecture", show_nested=False, direction="TB", rankdir="TB"):

    # User & Client Layer
    client_cluster = Cluster("Client Layer (Next.js Frontend)", margin="10")
    with client_cluster:
        mobile = Mobile("Mobile")
        desktop = Desktop("Desktop")
        user = User("User")
        browser = Browser("Web Browser")
        
        # User Interaction
        user -> browser
        browser -> mobile
        browser -> desktop
        
        # Local Environment
        local_env = Folder("Local Environment")
        wallet = Wallet("MetaMask")
        local_env += wallet
        
        # Next.js Application
        next_app = NextJs("Next.js App")
        browser -> next_app
        
        # Internal Components
        nft_context = Folder("NFTContext (State)")
        components = Folder("UI Components")
        utils = Folder("Utilities")
        
        next_app -> nft_context
        next_app -> components
        nft_context -> utils
        
        # Styling
        tailwind = Folder("Tailwind CSS")
        components -> tailwind

    # Blockchain & Off-Chain Storage Layer
    chain_cluster = Cluster("Blockchain & Off-Chain Storage", margin="10")
    with chain_cluster:
        # Smart Contracts
        contract = Solidity("NFTMarketplace.sol")
        contract_inherit = Folder("ERC721URIStorage")
        contract_inherit -> contract
        
        # Hardhat Environment
        hardhat = Hardhat("Hardhat Environment")
        hardhat -> contract
        
        # Polygon Network
        polygon = Server("Polygon Mumbai")
        contract -> polygon
        
        # IPFS & Infura
        ipfs = IPFS("IPFS Network")
        infura = API("Infura API")
        infura -> ipfs
        
        # Connection
        nft_context -> contract
        next_app -> infura
        next_app -> ipfs

    # Database Layer
    data_cluster = Cluster("Data Persistence", margin="10")
    with data_cluster:
        mongo = MongoDB("MongoDB")
        api_routes = Folder("Next.js API Routes")
        api_routes -> mongo
        next_app -> api_routes

    # Connect Layers
    user -> nft_context
    nft_context -> contract
    next_app -> infura
    next_app -> ipfs
    api_routes -> mongo