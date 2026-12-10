from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('GitHub/GitLab', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Deployer Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Docker Hub /\nQuay.io', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Kubernetes Cluster', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('depctl')
    n7 = I0('Build Server', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 >> Edge(label='A1. initiate build') >> n7
    n6 >> Edge(label='A2. fetch source') >> n1
    n6 >> Edge(label='A3. push image') >> n3
    n6 >> Edge(label='A4. trigger deploy') >> n4
    n2 >> Edge(label='B1. fetch source') >> n1
    n2 >> Edge(label='B2. initiate build') >> n7
    n2 >> Edge(label='B3. pull image') >> n3
    n2 >> Edge(label='B4. apply manifest') >> n4
