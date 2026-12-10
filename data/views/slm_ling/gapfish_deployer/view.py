from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Configuration', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('depctl CLI', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Deployer Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Event Stream\nLogger', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Kube Resource\nFetcher', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Kubernetes\nInfrastructure', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Git Commander', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Repository Fetcher', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Deploy Server\nCreator', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('Config Loader', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('Base64 Encoder', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. loads config') >> n10
    n10 >> Edge(label='A2. logs events') >> n4
    n4 >> Edge(label='A3. subscribes events') >> n3
    n3 >> Edge(label='A4. manages k8s\nresources') >> n6
    n7 >> Edge(label='B1. handles git\noperations') >> n8
    n8 >> Edge(label='B2. fetches k8s\nresources') >> n6
    n3 >> Edge(label='C1. logs deployment\nevents') >> n4
    n3 >> Edge(label='C2. fetches k8s\nresources') >> n5
    n5 >> Edge(label='C3. logs events') >> n4
    n5 >> Edge(label='C4. uses depctl') >> n2
    n9 >> Edge(label='D1. uses config') >> n1
    n9 >> Edge(label='D2. logs events') >> n4
    n9 >> Edge(label='D3. manages k8s\nresources') >> n6
    n3 >> Edge(label='E1. encodes artifacts') >> n11
    n9 >> Edge(label='F1. logs events') >> n4
    n9 >> Edge(label='F2. manages k8s\nresources') >> n6
    n7 >> Edge(label='G1. uses k8s') >> n6
