from diagrams import Cloud, Node
from diagrams.programming.language import JavaScript
from diagrams.programming.framework import Bootstrap
from diagrams.programming.language import HTML
from diagrams.programming.network import REST
from diagrams.programming.network import HTTP
from diagrams.programming.network import WebSocket
from diagrams.aws.blockchain import Blockchain
from diagrams.programming.language import Solidity
from diagrams.programming.network import RPC

# Define components based on metadata
frontend = Node("Frontend (Bootstrap 4)", Bootstrap)
user = Node("User / Issuer", Cloud)
oracle_contract = Node("TwitterOracle.sol", Solidity)
oracle_service = Node("Oraclize Network", Cloud)
bounty_contract = Node("TwitterBounty.sol", Solidity)
blockchain = Node("Ethereum Blockchain", Blockchain)
truffle = Node("Truffle / OpenZeppelin", Cloud)

# Define connections based on architecture
# Frontend to User
user >> frontend

# Frontend to Blockchain (via RPC)
frontend >> blockchain
blockchain >> frontend

# Frontend to Oracle Contract (Events, State)
frontend >> oracle_contract
oracle_contract >> frontend

# Frontend to Bounty Contract (Bounty Lifecycle)
frontend >> bounty_contract
bounty_contract >> frontend

# Oracle Contract to Oraclize Service (Data Fetching)
oracle_contract >> oracle_service
oracle_service >> oracle_contract

# Bounty Contract to Blockchain (Transactions, State)
bounty_contract >> blockchain
blockchain >> bounty_contract

# Oracle Contract to Blockchain (Event Logs)
oracle_contract >> blockchain
blockchain >> oracle_contract

# Truffle / OpenZeppelin to Contracts (Deployment/Management)
truffle >> bounty_contract
truffle >> oracle_contract

# Render diagram
Cloud("shawntabrizi_Ethereum-Twitter-Bounty\n(dApp Architecture Overview)")