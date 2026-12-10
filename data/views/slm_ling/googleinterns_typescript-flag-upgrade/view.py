from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Manipulator')
    n2 = I0('Runner')
    n3 = I0('Parser')
    n4 = I0('ErrorDetector')
    n5 = I0('Emitter')
    n6 = I1('TestApp', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('Logger')
    n8 = I1('ts-morph', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 - Edge(label='orchestrates', forward=True, reverse=True) - n3
    n2 - Edge(label='orchestrates', forward=True, reverse=True) - n4
    n2 - Edge(label='orchestrates', forward=True, reverse=True) - n1
    n2 - Edge(label='orchestrates', forward=True, reverse=True) - n5
    n2 - Edge(label='orchestrates', forward=True, reverse=True) - n6
    n2 - Edge(label='orchestrates', forward=True, reverse=True) - n7
    n3 - Edge(label='uses', forward=True, reverse=True) - n8
    n1 - Edge(label='uses', forward=True, reverse=True) - n8
    n4 - Edge(label='uses', forward=True, reverse=True) - n8
    n5 - Edge(label='uses', forward=True, reverse=True) - n8
    n6 - Edge(label='validates', forward=True, reverse=True) - n7
    n7 - Edge(label='handles', forward=True, reverse=True) - n8
