from diagrams import Diagram, Edge
from diagrams.custom import Custom
from diagrams.programming.framework import Nextjs, React
from diagrams.database import Database
from diagrams.aws.storage import S3
from diagrams.onprem.network import Internet
from diagrams.ibm.blockchain import SmartContract

with Diagram("NFT Marketplace DApp Architecture", direction="LR", filename="nft_marketplace_arch", outformat="png"):
    user = Internet("User / Browser")
    frontend = Custom("Frontend (React + Next.js)\nApp Router Structure")
    pages = Nextjs("Pages:\nindex | create-nft | nft-details\nmy-nfts | created-nfts | resell-nft")
    components = React("Components:\nNavbar | NFTCard | Modal | Loader | SearchBar\nContext: NFTContext.js")
    contract = SmartContract("Smart Contract\n(NFTMarketplace.sol)\nERC-721 Marketplace\nHardhat Deployed")
    ipfs = S3("IPFS\nNFT Metadata & Images\nPublic Gateways (Infura)")
    mongo = Database("MongoDB\nContact Form Data\nvia pages/api/contact.js")

    user >> Edge(label="HTTPS") >> frontend
    user >> Edge(label="Wallet Connect") >> contract
    frontend >> Edge(label="Web3Modal + ethers.js\nMetaMask Connection") >> contract
    frontend >> Edge(label="Fetch State") >> contract
    frontend >> Edge(label="List/Mint Transaction") >> contract
    frontend >> Edge(label="Purchase Transaction") >> contract
    frontend >> Edge(label="Query NFT State") >> contract
    frontend >> Edge(label="Upload NFT") >> ipfs
    frontend >> Edge(label="Fetch NFT Metadata") >> ipfs
    frontend >> Edge(label="HTTP API") >> mongo
    contract >> Edge(label="Metadata URI") >> ipfs