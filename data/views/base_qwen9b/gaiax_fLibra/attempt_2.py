from diagrams import Diagram, Cluster
from diagrams.gcp import Firebase
from diagrams.onprem.search import Elasticsearch
from diagrams.onprem.cloud import Serverless
from diagrams.generic.web import WebServer
from diagrams.generic.network import Internet
from diagrams.generic.os import Android
from diagrams.onprem.security import Vault
from diagrams.programming.language import JavaScript
from diagrams.programming.language import Python
from diagrams.programming.language import Go

with Diagram("Gaiax fLibra: Hybrid Decentralized Flea Market", show=False):
    
    # Layer 1: End Users & External Systems
    users = Cluster("Users & External Systems", show=True)
    user_browser = Client("User Browser", platform=Android)
    ipfs_gateway = Client("IPFS Gateway")
    eth_wallet = Client("Ethereum Wallet")
    external_systems = Client("External APIs")
    
    # Layer 2: Application Logic (Frontend)
    frontend = Cluster("Frontend Layer (Nuxt.js)", show=True)
    nuxt_app = WebServer("Nuxt.js Application")
    web3_plugin = Serverless("Web3.js Plugin")
    firebase_sdk = Serverless("Firebase SDK")
    ipfs_sdk = Serverless("IPFS Client")
    local_storage = Vault("Local Storage (Mnemonic)")
    nuxt_pages = Serverless("Pages (List, Post, Detail)")
    
    # Layer 3: Blockchain Infrastructure
    blockchain = Cluster("Blockchain Layer (Geth Testnet)", show=True)
    geth_node = Serverless("Geth Node (ID: 1515)")
    flibra_contract = Serverless("Flibra.sol (Escrow)")
    item_detail_contract = Serverless("ItemDetail.sol (Metadata)")
    
    # Layer 4: Off-Chain Data & Search
    data_layer = Cluster("Off-Chain Data Layer", show=True)
    firestore_db = Firebase("Firestore Database")
    elasticsearch = Elasticsearch("Elasticsearch (Search Index)")
    search_cache = Firebase("Firestore Search Cache")
    
    # Layer 5: Sync & Backend Services
    sync_services = Cluster("Sync & Backend Services", show=True)
    sync_engine = Serverless("Node.js Sync Engine")
    events_listener = Serverless("Firebase Event Listener")
    search_service = Serverless("Search Service")
    cleanup_script = Serverless("Cleanup Script")
    
    # User to App
    user_browser >> nuxt_app
    ipfs_gateway >> nuxt_app |label("Assets")
    eth_wallet >> nuxt_app |label("Auth/Sign")
    external_systems >> nuxt_app |label("Queries")
    
    # App Internal & Blockchain
    nuxt_app >> web3_plugin
    web3_plugin >> geth_node |label("Tx/Queries")
    geth_node >> flibra_contract
    geth_node >> item_detail_contract
    
    # App to Off-Chain Data
    nuxt_app >> firebase_sdk
    firebase_sdk >> firestore_db
    nuxt_app >> ipfs_sdk |label("Upload/Get")
    nuxt_app >> local_storage
    
    # Blockchain to Data Sync (Event Driven)
    flibra_contract >> events_listener |label("Emit Events")
    events_listener >> firestore_db |label("Update Metadata")
    events_listener >> elasticsearch |label("Index Data")
    
    # Search Flow
    nuxt_app >> search_service |label("Query")
    search_service >> elasticsearch |label("Fetch")
    search_service >> search_cache |label("Cache Result")
    nuxt_app >> search_cache |label("Display")
    cleanup_script >> search_cache |label("Clear Cache")
    
    # Cleanup Logic
    flibra_contract >> cleanup_script |label("Sold Events")
    cleanup_script >> elasticsearch |label("Delete")

    # Styling
    nuxt_app.out = True
    geth_node.out = True
    elasticsearch.out = True
    firestore_db.out = True
    web3_plugin.out = True