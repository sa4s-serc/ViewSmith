from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Kernel Space'):
        n4 = I0('Event Queue (perf\nmap)', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('User Space'):
        n1 = I0('TraceLeft CLI', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Event Aggregator', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Handler Battery', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Config Generator', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Network Monitor', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Build Environment', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Syscall Monitor', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External'):
        n7 = I1('Target Application')
    n1 >> Edge(label='A1. imports') >> n6
    n6 >> Edge(label='A2. uses') >> n9
    n6 >> Edge(label='A3. uses', decorate="true", lhead='cluster_Kernel Space') >> n4
    n6 >> Edge(label='A4. uses') >> n4
    n6 >> Edge(label='A5. generates') >> n5
    n5 >> Edge(label='A6. uses', lhead='cluster_Kernel Space') >> n4
    n5 >> Edge(label='A7. uses') >> n4
    n8 >> Edge(label='B1. imports') >> n5
    n8 >> Edge(label='B2. uses', lhead='cluster_Kernel Space') >> n4
    n8 >> Edge(label='B3. uses') >> n4
    n8 >> Edge(label='B4. uses') >> n9
    n10 >> Edge(label='C1. uses') >> n4
    n1 >> Edge(label='D1. uses') >> n4
    n1 >> Edge(label='D2. uses', lhead='cluster_Kernel Space') >> n4
    n1 >> Edge(label='D3. imports') >> n3
