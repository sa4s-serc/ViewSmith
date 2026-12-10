from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('React/Next.js')
    n2 = I1('Metamask', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('Smart Contracts\n(NFTMarketplace,\nNFTCollection)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('Backend Server\n(Express)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Web3.js')
    n7 = I1('NFTCard', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('MongoDB', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I1('NFTContext', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('Contact Form')
    n15 = I2('User (Wallet)')
    n16 = I1('Pages', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n15 >> Edge(label='1. Initiates\ntransactions via…') >> n2
    n2 >> Edge(label='2. Initiates\ntransactions via…') >> n5
    n5 >> Edge(label='3. Communicates with\nsmart contracts via M') >> n3
    n3 >> Edge(label='4. Handles API\nrequests and interact…') >> n4
    n4 >> Edge(label='5. Interacts with\nblockchain and IPFS') >> n8
    n15 >> Edge(label='6. Initiates\ntransactions via…') >> n2
    n2 >> Edge(label='7. Initiates\ntransactions via…') >> n5
    n5 >> Edge(label='8. Communicates with\nsmart contracts via M') >> n3
    n3 >> Edge(label='9. Handles API\nrequests and interact…') >> n4
    n4 >> Edge(label='10. Interacts with\nblockchain and IPFS') >> n8
    n15 >> Edge(label='11. Initiates\ntransactions via…') >> n2
    n2 >> Edge(label='12. Initiates\ntransactions via…') >> n5
    n5 >> Edge(label='13. Communicates with\nsmart contracts via M') >> n3
    n3 >> Edge(label='14. Handles API\nrequests and interact…') >> n4
    n4 >> Edge(label='15. Interacts with\nblockchain and IPFS') >> n8
    n15 >> Edge(label='16. Initiates\ntransactions via…') >> n2
    n2 >> Edge(label='17. Initiates\ntransactions via…') >> n5
