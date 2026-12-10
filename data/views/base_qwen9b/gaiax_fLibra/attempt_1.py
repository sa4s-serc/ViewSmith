from diagrams import Diagram, Cluster
from diagrams.aws.general import Client
from diagrams.onprem.network import Firewall
from diagrams.generic.web import WebServer
from diagrams.onprem.database import MongoDB
from diagrams.onprem.search import Elasticsearch
from diagrams.onprem.cloud import Serverless
from diagrams.programming.language import NodeJS
from diagrams.programming.language import Python
from diagrams.onprem.security import Vault
from diagrams.generic.os import Linux
from diagrams.generic.network import Internet
from diagrams.generic.network import LAN
from diagrams.programming.framework import Vue

with Diagram("Gaiax fLibra: Hybrid Decentralized Flea Market Architecture", show=False):
    
    # Internet & End Users
    users = Cluster("Users & External Access", direction=Diagram.TOP_TO_BOTTOM, show=True)
    browser = Client("User Browser")
    ipfs_gateway = Client("IPFS Gateway")
    eth_wallet = Client("Ethereum Wallet (MetaMask)")
    
    # Frontend Layer (Nuxt.js)
    frontend = Cluster("Frontend Layer (Nuxt.js)", direction=Diagram.TOP_TO_BOTTOM, show=True)
    nuxt_app = WebServer("Nuxt.js App")
    web3_plugin = Serverless("Web3.js Plugin")
    firebase_client = Serverless("Firebase SDK")
    ipfs_client = Serverless("IPFS Client")
    local_storage = Vault("Local Storage (Mnemonic)")
    
    # Blockchain Layer (Geth + Smart Contracts)
    blockchain = Cluster("Blockchain Layer (Geth Testnet)", direction=Diagram.TOP_TO_BOTTOM, show=True)
    geth_node = Serverless("Geth Node (ID: 1515)")
    flibra_contract = Serverless("Flibra.sol (Escrow)")
    item_detail_contract = Serverless("ItemDetail.sol (Metadata)")
    
    # Off-Chain Data Layer (Primary)
    data_layer = Cluster("Off-Chain Data Layer", direction=Diagram.TOP_TO_BOTTOM, show=True)
    firestore_db = MongoDB("Firebase Firestore")
    elasticsearch = Elasticsearch("Elasticsearch (Search Index)")
    search_cache = MongoDB("Firestore Search Cache")
    
    # Sync & Backend Services
    sync_services = Cluster("Sync & Backend Services", direction=Diagram.TOP_TO_BOTTOM, show=True)
    sync_engine = NodeJS("Node.js Sync Engine")
    events_listener = NodeJS("Firebase Event Listener")
    search_service = NodeJS("Search Service")
    cleanup_script = Serverless("Cleanup Script")
    
    # Connections: User to Frontend
    browser >> nuxt_app
    ipfs_gateway >> nuxt_app |label("Image Assets"|)
    eth_wallet >> nuxt_app |label("Auth/Sign"|)
    
    # Frontend Internal & to Blockchain
    nuxt_app >> web3_plugin
    web3_plugin >> geth_node |label("Tx Submission/Queries"|)
    geth_node >> flibra_contract
    geth_node >> item_detail_contract
    
    # Frontend to Off-Chain Data
    nuxt_app >> firebase_client
    firebase_client >> firestore_db
    nuxt_app >> ipfs_client |label("Upload/Retrieve"|)
    nuxt_app >> local_storage |label("Persist Mnemonic"|)
    
    # Blockchain to Off-Chain Data (Firehose)
    flibra_contract >> events_listener |label("Emit Events"|)
    events_listener >> firestore_db |label("Update Metadata"|)
    events_listener >> elasticsearch |label("Index Data"|)
    
    # Search Flow
    nuxt_app >> search_service |label("Query"|)
    search_service >> elasticsearch |label("Fetch"|)
    search_service >> search_cache |label("Cache Result"|)
    nuxt_app >> search_cache |label("Display"|)
    cleanup_script >> search_cache |label("Clear Cache"|)
    
    # Cleanup Logic
    flibra_contract >> cleanup_script |label("Sold Events"|)
    cleanup_script >> elasticsearch |label("Delete"|)

    # Styling
    nuxt_app.out = True
    geth_node.out = True
    elasticsearch.out = True
    firestore_db.out = True