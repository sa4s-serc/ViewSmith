from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Controls Worker'):
        n2 = I0('Business Logic\nLayer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Monaco Editor', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n14 = I0('UI Components', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Systems'):
        n9 = I0('Audio Devices', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('MIDI Controllers', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n13 = I0('Browser APIs', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Rendering Layer'):
        n3 = I0('Display Worker', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Canvas 2D Renderer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('ThreeJS Layer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I0('TypeScript\nTranspiler Worker', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n12 = I0('Inputs Subsystem', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 - Edge(label='uses', decorate="true", lhead='cluster_External Systems', forward=True, reverse=True) - n9
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n11
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n13
    n2 - Edge(label='imports', forward=True, reverse=True) - n14
    n2 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n10
    n14 - Edge(label='uses', decorate="true", lhead='cluster_External Systems', forward=True, reverse=True) - n9
    n14 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n14 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n11
    n14 - Edge(label='integrates', forward=True, reverse=True) - n6
    n3 - Edge(label='imports', forward=True, reverse=True) - n12
    n3 - Edge(label='imports', forward=True, reverse=True) - n5
    n3 - Edge(label='uses', decorate="true", lhead='cluster_External Systems', forward=True, reverse=True) - n9
    n3 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n9
    n3 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n11
    n3 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n13
    n5 - Edge(label='imports', forward=True, reverse=True) - n12
    n5 - Edge(label='uses', decorate="true", lhead='cluster_External Systems', forward=True, reverse=True) - n9
    n4 - Edge(label='uses', decorate="true", forward=True, reverse=True) - n13
