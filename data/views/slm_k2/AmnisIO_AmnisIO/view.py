from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n3 = I2('AmnisIO CLI')
    with Cluster('TypeScript reactive programming'):
        n1 = I0('@amnisio/arduino-uno\nboard/framework', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I1('Developer')
        n4 = I0('rivulet stream\nlibrary', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Transpilation'):
        n6 = I0('typewriter\ntranspiler', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Board/Framework C\n(gyrus)', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Build and deploy'):
        n5 = I0('Arduino UNO', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('PlatformIO', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='uses') >> n1
    n3 >> Edge(label='uses') >> n4
    n3 >> Edge(label='uses') >> n5
    n3 >> Edge(label='uses') >> n6
    n3 >> Edge(label='uses') >> n7
    n3 >> Edge(label='uses') >> n8
    n2 >> Edge(label='writes programs using') >> n4
    n2 >> Edge(label='imports bindings from') >> n1
    n6 >> Edge(label='transpiles into C\ncompatible with') >> n8
    n7 >> Edge(label='builds and deploys to') >> n5
    n5 >> Edge(label='runs natively') >> n8
