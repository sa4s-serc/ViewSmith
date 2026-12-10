from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Host'):
        n1 = I0('Controls Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n2 = I0('Main Worker', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I1('Main Thread')
        n4 = I0('BroadcastChannel', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Layer: Presentation'):
        n9 = I0('Features', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Layer: Data Access'):
        n6 = I0('Inputs Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Layer: Business Logic'):
        n7 = I0('Scriptables', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Subsystem: Rendering'):
        n5 = I0('Canvas Rendering\nEngine', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('WebGPU Shaders', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 - Edge(label='initializes', forward=True, reverse=True) - n1
    n3 - Edge(label='manages state', forward=True, reverse=True) - n2
    n1 - Edge(label='imports UI components', forward=True, reverse=True) - n9
    n1 - Edge(label='uses rendering backend', forward=True, reverse=True) - n10
    n9 - Edge(label='uses rendering backend', forward=True, reverse=True) - n10
    n2 - Edge(label='imports UI logic', forward=True, reverse=True) - n1
    n2 - Edge(label='executes update loops', forward=True, reverse=True) - n7
    n6 - Edge(label='provides data sources', forward=True, reverse=True) - n7
    n7 - Edge(label='drives visual updates', forward=True, reverse=True) - n9
    n7 - Edge(label='triggers rendering', forward=True, reverse=True) - n5
    n4 - Edge(label='sends state updates', forward=True, reverse=True) - n2
    n4 - Edge(label='receives state updates', forward=True, reverse=True) - n1
