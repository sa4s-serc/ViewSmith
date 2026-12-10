from diagrams import Diagram, Cluster
from diagrams.programming.framework import NextJs
from diagrams.onprem.database import MongoDB
from diagrams.blockchain import Solidity
from diagrams.onprem.cloud import IPFS
from diagrams.onprem.network import Infura
from diagrams.generic.device import Mobile, Desktop
from diagrams.generic.misc import User, Wallet
from diagrams.programming.language import JavaScript
from diagrams.generic.web import Browser
from diagrams.generic.computer import Server
from diagrams.generic.os import Linux
from diagrams.generic.file import Folder
from diagrams.onprem.iac import Hardhat

with Diagram("Anime NFT Marketplace Architecture", show_nested=False, direction="TB", rankdir="TB"):
    
    # User & Client Layer
    user_cluster = Cluster("Client Side (Next.js Frontend)", margin="10")
    with user_cluster:
        mobile = Mobile("Mobile App")
        desktop = Desktop("Desktop Browser")
        user = User("User")
        browser = Browser("Web Browser")
        
        # Connecting User to Devices
        user <- browser
        mobile -.-> desktop
        
        # Local Environment
        local_env = Folder("Local Machine")
        wallet = Wallet("MetaMask/Wallet")
        browser <- wallet
        
        # Next.js Application
        next_app = NextJs("Next.js App")
        browser <- next_app
        
        # Components & State
        nft_context = Folder("NFTContext (State)")
        components = Folder("UI Components")
        
        next_app -= nft_context
        next_app -= components
        
        # Utilities
        utils = Folder("Utilities")
        nft_context -= utils
        
        # External Dependency: MongoDB (Contact Form)
        mongo_db = MongoDB("MongoDB")
        api_routes = Folder("API Routes")
        api_routes -= mongo_db
        next_app -= api_routes
        
        # Styling
        tailwind = Folder("Tailwind CSS")
        global_styles = Folder("Global Styles")
        components -= global_styles
        next_app -= tailwind

    # Network Layer
    network_cluster = Cluster("Network & Blockchain Integration", margin="10")
    with network_cluster:
        # Public Networks
        ipfs = IPFS("IPFS Network")
        infura = Infura("Infura API")
        polygon = Server("Polygon Mumbai Testnet")
        
        # Connecting to External Services
        nft_context -.- ipfs
        nft_context -.- infura
        
        # Smart Contract Interaction
        contract_node = Solidity("NFTMarketplace.sol")
        nft_context -.- contract_node
        contract_node == polygon
        
        # Hardhat Build Environment
        hardhat_env = Hardhat("Hardhat Environment")
        contract_node -.-> hardhat_env

    # Data Flow Arrows
    user -> nft_context
    nft_context -> next_app
    next_app -> ipfs
    next_app -> infura
    next_app -> contract_node
    contract_node -> polygon
    api_routes -> mongo_db
    components -> global_styles
    components -> tailwind