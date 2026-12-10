from diagrams import Diagram, User, Edge, Box
from diagrams.programming.language import Solidity
from diagrams.programming.language import Javascript
from diagrams.onprem.web import Bootstrap
from diagrams.onprem.network import Docker
from diagrams.onprem.security import MetaMask
from diagrams.onprem.database import Ganache
from diagrams.programming.framework import Truffle
from diagrams.custom import Custom

with Diagram("Ethereum Twitter Bounty Architecture", show_owner=False):
    
    # --- User Layer ---
    User("User", "Tw