from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('TwitterOracle\ncontract', shape='box', style='rounded,filled', fillcolor='#F3E8F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('Frontend Web App')
    n3 = I0('OpenZeppelin\nlibraries', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Oraclize oracle\nservice', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Truffle framework', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Ethereum\nblockchain\n(Ganache)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Twitter', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('MetaMask wallet')
    n9 = I0('Oraclize API\nLibrary', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('ethereum-bridge', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('lite-server', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='signs transactions') >> n8
    n2 >> Edge(label='interacts with\ncontract') >> n1
    n2 >> Edge(label='connects to local\nnetwork') >> n6
    n2 >> Edge(label='displays tweet text') >> n7
    n2 >> Edge(label='uses contract\ntypes/ABI') >> n3
    n2 >> Edge(label='compiles and migrates\ncontracts') >> n5
    n2 >> Edge(label='makes oracle queries') >> n9
    n2 >> Edge(label='connects to bridge') >> n10
    n2 >> Edge(label='queries oracle') >> n4
    n1 >> Edge(label='verifies tweet text') >> n7
    n1 >> Edge(label='makes oracle queries') >> n9
    n1 >> Edge(label='inherits Ownable,\nPausable, Destructible') >> n3
    n1 >> Edge(label='receives callback with\ntweet data') >> n4
    n1 >> Edge(label='deployed and executed\non') >> n6
    n11 >> Edge(label='serves', decorate="true") >> n1
    n1 >> Edge(label='compiled and migrated') >> n5
    n1 >> Edge(label='resolver enables\ncallback') >> n10
