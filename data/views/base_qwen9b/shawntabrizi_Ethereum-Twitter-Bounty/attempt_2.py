from diagrams import Diagram, User, Edge, Box, SubGraph
from diagrams.programming.language import Solidity, Javascript, Python
from diagrams.onprem.web import Bootstrap
from diagrams.onprem.network import Docker
from diagrams.onprem.security import MetaMask
from diagrams.programming.framework import Truffle
from diagrams.custom import Custom

# Define custom icons if specific ones are not available in standard library
# Using generic representations for Web3 and Social components if needed

with Diagram("Ethereum Twitter Bounty Architecture", show_owner=False, direction="TB", rankdir="TB"):
    
    # --- User Layer ---
    SubGraph("Client Layer", margin_left=10):
        User("Twitter User", "Twitter User")
        WebClient("Web Browser", "Web3 Client", app="Chrome")
        
    # --- On-Chain Layer ---
    SubGraph("On-Chain Layer (Ethereum)", margin_left=10):
        
        # Blockchain Node
        Ganache("Ganache/Metamask", "Ethereum Node")
        
        # Smart Contracts
        Box("TwitterOracle.sol", Solidity, app="Oraclize", note="Off-chain data fetcher via Oraclize", margin=0)
        Box("TwitterBounty.sol", Solidity, app="OpenZeppelin", note="Business Logic & State Machine", margin=0)
        
        # Base Contracts (OpenZeppelin)
        Box("OpenZeppelin.sol", Solidity, app="Base Contracts", note="Pausable, Ownable, Destructible", margin=0)

    # --- Off-Chain Services ---
    SubGraph("Off-Chain Services", margin_left=10):
        
        # Frontend
        SubGraph("Frontend (Bootstrap 4)", margin_left=5):
            WebClient("index.html", "HTML/CSS")
            WebClient("app.js", "JavaScript/Truffle Web3", app="NodeJS")
            
        # Oracle Service
        Service("Oraclize", "Oracle Service", app="External API")
        
        # Twitter API (Implicitly used by Oraclize)
        Service("Twitter API", "Social Data Source")

    # --- Build & Deployment ---
    SubGraph("Development & Deployment", margin_left=10):
        Docker("Truffle Suite", "Development Framework", app="Truffle")
        Code("migrations/", "Deployment Scripts")

    # --- Connections ---
    
    # User Interaction
    User("Twitter User") >> Edge(label="Post Tweet") >> WebClient("Web Browser")
    WebClient("Web Browser") >> Edge(label="Connect Wallet") >> Ganache("Ganache/Metamask")
    
    # Frontend to Blockchain
    WebClient("Web Browser") >> Edge(label="ABI Encoded TX") >> Ganache("Ganache/Metamask")
    Ganache("Ganache/Metamask") >> Edge(label="Event Listener") << WebClient("Web Browser")
    
    # Smart Contract Logic
    TwitterOracle.sol >> Edge(label="using Oraclize") >> Service("Oraclize")
    Service("Oraclize") >> Edge(label="Callback: LogTextUpdate") >> TwitterBounty.sol
    TwitterOracle.sol >> Edge(label="Dependency") << TwitterBounty.sol
    TwitterBounty.sol >> Edge(label="Inherits") << OpenZeppelin.sol
    
    # Oracle Service to Twitter
    Service("Oraclize") >> Edge(label="Fetch Tweet Text") >> Service("Twitter API")
    
    # Development Flow
    Docker("Truffle Suite") >> Code("migrations/")
    Code("migrations/") >> Edge(label="Deploys Contracts") >> Ganache("Ganache/Metamask")