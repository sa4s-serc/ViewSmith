from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('User Interface\nLayer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Data Management\nLayer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('File I/O Utilities', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Primary Annotator')
    n7 = I0('ARGAEL Core\nService', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Configuration\nManager', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Stores'):
        n4 = I0('Proposals Data\nStore', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Results Data Store', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Users Data Store', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 - Edge(label='imports', forward=True, reverse=True) - n7
    n1 - Edge(label='imports', forward=True, reverse=True) - n2
    n1 - Edge(label='imports', forward=True, reverse=True) - n3
    n1 - Edge(label='uses', forward=True, reverse=True) - n5
    n1 - Edge(label='uses', forward=True, reverse=True) - n9
    n7 - Edge(label='imports', forward=True, reverse=True) - n3
    n7 - Edge(label='uses', forward=True, reverse=True) - n5
    n7 - Edge(label='uses', forward=True, reverse=True) - n9
    n7 - Edge(label='uses', forward=True, reverse=True) - n4
    n2 - Edge(label='imports', forward=True, reverse=True) - n7
    n2 - Edge(label='uses', forward=True, reverse=True) - n5
    n2 - Edge(label='uses', forward=True, reverse=True) - n9
    n8 - Edge(label='imports', forward=True, reverse=True) - n7
    n8 - Edge(label='imports', forward=True, reverse=True) - n3
