from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('host'):
        n1 = I0('Angular Framework')
        n2 = I1('State', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I1('React Package', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I1('Coding Package', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('Data Structures\nPackage', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I1('DOM', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I1('JavaScript Package', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I1('Angular Package', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I1('How Web Works\nPackage', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('External Systems')
        n13 = I1('HTML Package', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n14 = I1('CSS Package', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n15 = I0('MyComponent')
    n1 >> Edge(label='uses') >> n2
    n1 >> Edge(label='uses') >> n4
    n1 >> Edge(label='uses') >> n5
    n1 >> Edge(label='uses') >> n8
    n1 >> Edge(label='uses') >> n13
    n1 >> Edge(label='uses') >> n14
    n1 >> Edge(label='uses') >> n11
    n1 >> Edge(label='uses') >> n10
    n3 >> Edge(label='uses') >> n2
    n3 >> Edge(label='uses') >> n12
    n3 >> Edge(label='uses') >> n6
    n3 >> Edge(label='uses') >> n13
    n3 >> Edge(label='uses') >> n14
    n3 >> Edge(label='uses') >> n8
    n3 >> Edge(label='uses') >> n4
    n3 >> Edge(label='uses') >> n5
    n3 >> Edge(label='uses') >> n11
    n12 >> Edge(label='consumes', decorate="true") >> n10
    n12 >> Edge(label='consumes', decorate="true") >> n13
    n15 >> Edge(label='uses') >> n6
