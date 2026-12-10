from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('CLI Tool\n(typescript-flag-upgrade)', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('TypeScript\nCompiler API', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Input TypeScript\nProject', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Manipulators', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Parser', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Emitters', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Error Detector', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Logger', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('tsconfig.json', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('ts-morph Library', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I1('Engineer (User)')
    n1 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n2
    n1 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n3
    n1 - Edge(label='imports', forward=True, reverse=True) - n4
    n1 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n1 - Edge(label='imports', forward=True, reverse=True) - n8
    n4 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n2
    n4 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n3
    n1 - Edge(label='imports', forward=True, reverse=True) - n7
    n7 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n2
    n7 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n3
    n1 - Edge(label='imports', forward=True, reverse=True) - n6
    n1 - Edge(label='imports', forward=True, reverse=True) - n5
    n5 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n3
    n6 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n3
    n5 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n10
    n1 - Edge(label='runs', forward=True, reverse=True) - n11
    n8 - Edge(label='reports to', forward=True, reverse=True) - n11
