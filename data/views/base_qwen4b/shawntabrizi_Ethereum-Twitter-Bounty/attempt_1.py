from diagrams import Cloud, Node
from diagrams.aws.blockchain import Blockchain
from diagrams.programming.language import Solidity
from diagrams.programming.framework import Bootstrap
from diagrams.programming.framework import JavaScript
from diagrams.programming.language import HTML
from diagrams.programming.network import Internet
from diagrams.programming.network import REST
from diagrams.programming.network import HTTP
from diagrams.programming.network import WebSocket
from diagrams.aws.security import IAM
from diagrams.programming.language import JavaScript as JS
from diagrams.aws.blockchain import Blockchain as EthereumBlockchain

# Define the components
frontend = Node("Twitter Bounty Frontend\n(Bootstrap 4)", Bootstrap)
browser = Node("User Browser", Internet)
oracle = Node("Oraclize Oracle Service", Cloud)
twitter_api = Node("Twitter API", Cloud)
twitter_contract = Node("TwitterOracle.sol\n(Data Layer)", Solidity)
bounty_contract = Node("TwitterBounty.sol\n(Business Logic)", Solidity)
blockchain = Node("Ethereum Blockchain", EthereumBlockchain)
github = Node("GitHub Repository", Cloud)
truffle = Node("Truffle / OpenZeppelin", Cloud)

# Define the connections with styles
browser >> frontend
browser >> twitter_contract
frontend >> browser
frontend >> bounty_contract

# Oracle Interaction
frontend >> oracle
oracle >> twitter_contract
frontend >> twitter_contract

# Twitter API Interaction
oracle >> twitter_api
twitter_api >> oracle

# On-Chain Blockchain Interaction
twitter_contract >> blockchain
bounty_contract >> blockchain
blockchain >> twitter_contract
blockchain >> bounty_contract

# Development Workflow
github >> truffle
truffle >> bounty_contract
truffle >> twitter_contract

# Add Edge Labels for communication types
edge_label1 = Node("HTTP/REST")
edge_label2 = Node("Confirmations")
edge_label3 = Node("Event Logs")
edge_label4 = Node("State Transitions")
edge_label5 = Node("Pull Payment")

frontend ~~~ edge_label1 ~~~ blockchain
twitter_contract ~~~ edge_label2 ~~~ blockchain
blockchain ~~~ edge_label3 ~~~ twitter_contract
bounty_contract ~~~ edge_label4 ~~~ twitter_contract
bounty_contract ~~~ edge_label5 ~~~ twitter_contract

# Render the diagram
Cloud("shawntabrizi_Ethereum-Twitter-Bounty\n(dApp Architecture)")