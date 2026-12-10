from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Deployment Resource'):
        n3 = I0('Database', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Performance\nComponent', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Load Balancer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Network Component'):
        n5 = I0('Security Component', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Service'):
        n7 = I1('Client')
    n8 = I0('Function', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 >> Edge(label='data flow', decorate="true", ltail='cluster_Deployment Resource', lhead='cluster_Network Component') >> n5
    n3 >> Edge(label='communication', ltail='cluster_Deployment Resource') >> n5
    n7 >> Edge(label='API calls', ltail='cluster_External Service', lhead='cluster_Deployment Resource') >> n3
    n8 >> Edge(label='API calls', lhead='cluster_Deployment Resource') >> n3
    n10 >> Edge(label='communication') >> n11
    n11 >> Edge(label='data flow', decorate="true") >> n10
    n5 >> Edge(label='communication') >> n3
    n8 >> Edge(label='data flow', decorate="true") >> n3
    n9 >> Edge(label='communication') >> n10
    n9 >> Edge(label='communication') >> n11
