from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Frontend\n(React/Next.js\nclient)')
    n2 = I1('Express Backend\nServer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('NFTMarketplace\nsmart contract', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('MetaMask Wallet', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('Hardhat local EVM\ntestnet', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('MongoDB', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('IPFS', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I2('User (wallet\nholder)')
    n9 = I1('NFTContext (Web3\ncontext provider)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I2('User (browser with\nMetamask wallet)')
    n11 = I1('Web3.js library', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I1('Pages', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 >> Edge(label='A1. initiates\nmint/offer/buy/cancel') >> n1
    n1 >> Edge(label='A2. communicates with\ncontracts') >> n11
    n1 >> Edge(label='A3. signs and submits\ntransactions') >> n4
    n1 >> Edge(label='A4. orchestrates\ncontract calls') >> n9
    n9 >> Edge(label='A5. createToken,\ncreateMarketSale,…') >> n3
    n3 >> Edge(label='A6. executes and\nconfirms transactions') >> n5
    n1 >> Edge(label='A7. stores NFT\nmetadata, generates…') >> n7
    n7 >> Edge(label='A8. hash recorded\non-chain') >> n3
    n2 >> Edge(label='B1. stores backend\ndata') >> n6
    n12 >> Edge(label='C1. page structure\nimports UI') >> n1
    n12 >> Edge(label='C2. wallet integration') >> n4
    n12 >> Edge(label='C3. metadata access') >> n7
