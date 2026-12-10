from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client'):
        n5 = I1('User Client')
    with Cluster('Database'):
        n2 = I0('MySQL Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Pool', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Service'):
        n3 = I0('Game Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Data Collection', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Real-time Communication'):
        n4 = I0('Socket.io', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='A1. 5 files', ltail='cluster_Client') >> n6
    n5 >> Edge(label='B1. 3 files') >> n4
    n5 >> Edge(label='B2. 2 files') >> n3
    n5 >> Edge(label='B3. 2 files') >> n6
    n5 >> Edge(label='B4. 1 file') >> n8
    n5 >> Edge(label='C1. 1 file', ltail='cluster_Client') >> n8
    n8 >> Edge(label='C2. 1 file', lhead='cluster_Client') >> n5
    n3 >> Edge(label='D1. 1 file', lhead='cluster_Client') >> n5
    n3 >> Edge(label='D2. 1 file') >> n8
    n5 >> Edge(label='E1. 1 file') >> n2
