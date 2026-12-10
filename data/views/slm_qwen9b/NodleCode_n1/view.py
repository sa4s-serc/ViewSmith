from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Nodle Cloud', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Dialog DA14531\nDevelopment Kit', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('Nodle Mobile App')
    n4 = I1('Python Script\nEnvironment')
    n5 = I1('Administrator\nWorkstation')
    n6 = I0("User's PC\n(Windows)", shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 - Edge(label='runs on', forward=True, reverse=True) - n6
    n6 - Edge(label='connects to', forward=True, reverse=True) - n2
    n4 - Edge(label='manages', forward=True, reverse=True) - n2
    n3 - Edge(label='detects', forward=True, reverse=True) - n2
    n3 - Edge(label='relays to', forward=True, reverse=True) - n1
    n4 - Edge(label='queries', forward=True, reverse=True) - n1
