from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client Layer'):
        n1 = I0('Frontend', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('User')
        n6 = I2('Superhero Wallet')
    with Cluster('Application Services'):
        n4 = I0('Oracle Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Process Prediction\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Blockchain Layer'):
        n2 = I0('Smart Contract', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Aeternity\nBlockchain', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Infrastructure'):
        n8 = I0('IPFS (Pinata)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Coingecko API', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='A1. initiates\nprediction') >> n1
    n1 >> Edge(label='A2. auth sign tx') >> n6
    n1 >> Edge(label='A3. invoke contract') >> n3
    n1 >> Edge(label='A4. fetch nft image') >> n8
    n7 >> Edge(label='B1. check prediction\nstatus') >> n3
    n7 >> Edge(label='B2. trigger oracle\nquery') >> n4
    n4 >> Edge(label='B3. fetch asset price') >> n9
    n4 >> Edge(label='B4. submit oracle\nresult') >> n3
    n7 >> Edge(label='B5. resolve winner') >> n2
    n2 >> Edge(label='B6. execute logic mint') >> n3
