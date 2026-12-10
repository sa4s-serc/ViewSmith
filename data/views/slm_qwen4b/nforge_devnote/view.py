from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Core Storage Layer'):
        n1 = I0('Git Filesystem\nSubsystem', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Git Repository\nStore', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Client Layer'):
        n2 = I0('Client Application', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Document Model', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Integrations'):
        n3 = I0('Internationalization\nService', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('User Configuration', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('Naver Mail Service', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('Wiki Rollback\nService', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='uses', decorate="true") >> n4
    n1 >> Edge(label='uses', decorate="true") >> n5
    n1 >> Edge(label='uses', decorate="true") >> n6
    n1 >> Edge(label='uses', decorate="true") >> n3
    n1 >> Edge(label='uses', decorate="true") >> n8
    n1 >> Edge(label='depends on') >> n7
