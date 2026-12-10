from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams.onprem.client import User as I1
from diagrams import Node as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Coffee Machine\nClient')
    n2 = I1('Home Assistant')
    n3 = I2('Private Tangle\nTestnet', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('Flash Server\n(Service Provider)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I2('MQTT Broker', shape='cds', style='rounded,filled', fillcolor='#FFFFFF', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I2('MongoDB', shape='cds', style='rounded,filled', fillcolor='#FFFFFF', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I2('IOTA Sensor\nComponent', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I2('IOTA Node\n(iri-node)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I2('IOTA Tangle\nUtility\nCoordinator', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I2('IOTA Tangle\nNetwork Spammer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='A1. communication') >> n5
    n5 >> Edge(label='A2. communication') >> n1
    n1 >> Edge(label='A3. code link') >> n8
    n1 >> Edge(label='A4. code link', decorate="true") >> n9
    n1 >> Edge(label='A5. code link') >> n10
    n1 >> Edge(label='A6. code link') >> n4
    n1 >> Edge(label='A7. code link') >> n6
    n1 >> Edge(label='A8. code link') >> n3
    n1 >> Edge(label='A9. documentation') >> n2
    n7 >> Edge(label='B1. code link') >> n2
    n7 >> Edge(label='B2. code link') >> n8
    n8 >> Edge(label='B3. code link') >> n9
    n10 >> Edge(label='C1. code link') >> n8
    n9 >> Edge(label='D1. code link') >> n10
    n2 >> Edge(label='E1. code link') >> n7
