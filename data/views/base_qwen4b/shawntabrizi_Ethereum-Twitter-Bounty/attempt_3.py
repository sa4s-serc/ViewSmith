from diagrams import Cloud, Node, Link, Box
from diagrams.programming.language import JavaScript, Solidity
from diagrams.programming.framework import Bootstrap, HTML
from diagrams.programming.network import HTTP, WebSocket
from diagrams.aws.blockchain import Blockchain
from diagrams.programming.generic import ExternalService

# Define components based on metadata
frontend = Node("Frontend (Bootstrap 4 / HTML/JS)", Box([Bootstrap, HTML]))
user = Node("User / Issuer", Cloud)
oracle_contract = Node("TwitterOracle.sol", Solidity)
oracle_service = Node("Oraclize Network", ExternalService)
bounty_contract = Node("TwitterBounty.sol", Solidity)
blockchain = Node("Ethereum Blockchain", Blockchain)
truffle_env = Node("Truffle / OpenZeppelin / Web3.js", Cloud)

# Define connections based on architecture
# Frontend to User
user >> frontend

# Frontend to Blockchain (via RPC/WebSocket for events)
frontend >> blockchain
blockchain >> frontend

# Frontend to Bounty Contract (Bounty Lifecycle, Payouts)
frontend >> bounty_contract
bounty_contract >> frontend

# Frontend to Oracle Contract (Events, State updates via events)
frontend >> oracle_contract
oracle_contract >> frontend

# Oracle Contract to Oraclize Service (Data Fetching)
oracle_contract >> oracle_service
oracle_service >> oracle_contract

# Oracle Contract to Blockchain (Events, Logs, State)
oracle_contract >> blockchain
blockchain >> oracle_contract

# Bounty Contract to Blockchain (Transactions, State)
bounty_contract >> blockchain
blockchain >> bounty_contract

# Truffle / OpenZeppelin to Contracts (Deployment/Management)
truffle_env >> bounty_contract
truffle_env >> oracle_contract

# Render diagram
Cloud("shawntabrizi_Ethereum-Twitter-Bounty\n(dApp Architecture Overview)")