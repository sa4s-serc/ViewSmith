from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('AmnisIO Toolchain'):
        n1 = I0('AmnisIO CLI')
        n2 = I1('Gyrus', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I1('Typewriter', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('Rivulet', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I1('PlatformIO', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Target Environment'):
        n7 = I1('Arduino UNO', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('User'):
        n3 = I2('Developer')
    n1 >> Edge(label='uses board context') >> n2
    n1 >> Edge(label='targets hardware') >> n7
    n1 >> Edge(label='invokes transpilation') >> n4
    n1 >> Edge(label='orchestrates build') >> n6
    n1 >> Edge(label='integrates stream\nlogic') >> n5
    n3 >> Edge(label='imports stream library') >> n5
    n3 >> Edge(label='imports board\nframework') >> n2
    n4 >> Edge(label='generates compatible C') >> n7
    n6 >> Edge(label='flashes firmware') >> n7
