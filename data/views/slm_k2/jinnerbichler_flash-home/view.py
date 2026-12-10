from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Flash Server\nCoffee Machine')
    n2 = I1('Home Assistant', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('Flash Server\nService Provider', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('Private Tangle\nTestnet (IRI)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('MQTT Broker', shape='cds', style='rounded,filled', fillcolor='#FFFFFF', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('MongoDB (coffee)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='1. publishes coffee\ncommands') >> n5
    n5 >> Edge(label='2. subscribes to\ncoffee topics') >> n1
    n1 >> Edge(label='3. opens/manages flash\nchannel') >> n3
    n1 >> Edge(label='4. stores seed and\ntransaction data') >> n6
    n1 >> Edge(label='5. settles flash\nchannel payment') >> n4
    n1 >> Edge(label='6. uses Home Assistant\nAPI/configuration') >> n2
