from diagrams import Diagram, Edge
from diagrams.onprem.client import User
from diagrams.onprem.network import Nginx
from diagrams.custom import Custom
from diagrams.aws.blockchain import Blockchain

# Ethereum-Twitter-Bounty Architecture Diagram
# Three-tier system: Frontend dApp -> TwitterBounty.sol -> TwitterOracle.sol (Oraclize bridge)

with Diagram("Ethereum-Twitter-Bounty Architecture", direction="LR", show=False):

    # --- Frontend Tier ---
    user = User("User\n(Browser / Wallet)")

    # Nginx serves the static dApp
    static_server = Nginx("Lite-server\n(localhost:3000)")

    # --- Backend Tier: Smart Contracts ---
    ganache = Custom("Ganache\n(RPC: localhost:8545)",
                   "./ganache_icon.png")
    bounty_contract = Custom("TwitterBounty.sol\n"
                             "createBounty | contribute | fulfillBounty | changePayout | closeBounty",
                            "./bounty_icon.png")

    oracle_contract = Custom("TwitterOracle.sol\n"
                             "oraclizeTweet() | getTweetText()",
                            "./oracle_icon.png")

    oraclize_bridge = Custom("Oraclize.it\n(HTTP bridge)",
                              "./oraclize_icon.png")

    # --- Connections ---
    user >> Edge(label="HTTPS", color="dodgerblue", style="bold") >> static_server

    static_server >> Edge(label="Web3.js 0.19.0",
                         color="firebrick", style="dashed") >> ganache

    ganache >> Edge(label="Ethereum TX",
                    color="forestgreen", style="bold") >> bounty_contract

    bounty_contract >> Edge(label="external call",
                            color="purple", style="dashed") >> oracle_contract

    oraclize_bridge >> Edge(label="HTTP",
                            color="darkorange", style="dashed") >> oracle_contract

    # Deployment topology note
    ganache >> Edge(label="deploys",
                    color="gray", style="dashed") >> bounty_contract
    ganache >> Edge(label="deploys (5 ETH)",
                    color="gray", style="dashed") >> oracle_contract

# Render
print("Diagram defined successfully.")
```