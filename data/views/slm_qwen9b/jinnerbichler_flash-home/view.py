from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Coffee Client')
    n2 = I1('IOTA Testnet\n(Coordinator)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('Flash Server\n(Service Provider)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Home Assistant')
    n5 = I1('MQTT Broker', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('MongoDB (Provider)', shape='cds', style='rounded,filled', fillcolor='#FFFFFF', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. publish payment') >> n5
    n1 >> Edge(label='A2. finalize\ntransaction') >> n2
    n3 >> Edge(label='B1. subscribe payment') >> n5
    n3 >> Edge(label='B2. store state') >> n6
    n4 >> Edge(label='C1. subscribe status') >> n5
    n4 >> Edge(label='C2. verify transaction') >> n2
    n4 >> Edge(label='C3. query state') >> n6
    n1 >> Edge(label='D1. trigger update') >> n4
