from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Configuration'):
        n4 = I0('Documentation', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('External Systems', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Application'):
        n1 = I0('ArgaelForm', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('IOManager', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('DataManager', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('ReportFormatter', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('InitParams', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Management'):
        n2 = I0('Data Stores', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Connectors', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Resources', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 - Edge(label='imports', lhead='cluster_Configuration', forward=True, reverse=True) - n4
    n1 - Edge(label='imports', forward=True, reverse=True) - n3
    n1 - Edge(label='uses', forward=True, reverse=True) - n2
    n1 - Edge(label='uses', forward=True, reverse=True) - n7
    n1 - Edge(label='uses', forward=True, reverse=True) - n8
    n1 - Edge(label='imports', forward=True, reverse=True) - n5
    n1 - Edge(label='uses', forward=True, reverse=True) - n6
    n1 - Edge(label='uses', forward=True, reverse=True) - n4
    n5 - Edge(label='imports', forward=True, reverse=True) - n3
    n5 - Edge(label='uses', forward=True, reverse=True) - n2
    n5 - Edge(label='uses', forward=True, reverse=True) - n7
    n11 - Edge(label='imports', lhead='cluster_Configuration', forward=True, reverse=True) - n4
    n11 - Edge(label='uses', forward=True, reverse=True) - n2
    n11 - Edge(label='uses', forward=True, reverse=True) - n7
    n11 - Edge(label='uses', forward=True, reverse=True) - n8
    n10 - Edge(label='imports', forward=True, reverse=True) - n3
    n10 - Edge(label='imports', lhead='cluster_Configuration', forward=True, reverse=True) - n4
