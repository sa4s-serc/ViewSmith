from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams.onprem.client import User as I1
from diagrams import Node as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Frontend\nApplication')
    n2 = I1('User')
    n3 = I2('NFTMarketplace\nSmart Contract', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('Ethereum\nBlockchain', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I2('MongoDB', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I2('IPFS', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Metamask Wallet')
    n9 = I2('Pages', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='A1. initiate\ntransaction') >> n8
    n8 >> Edge(label='A2. sign and submit') >> n4
    n4 >> Edge(label='A3. execute contract\nlogic') >> n3
    n1 >> Edge(label='B1. render ui') >> n9
    n1 >> Edge(label='B2. upload metadata') >> n6
    n9 >> Edge(label='B3. sync state') >> n5
    n1 >> Edge(label='B4. invoke contract') >> n3
