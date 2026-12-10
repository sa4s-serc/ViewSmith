from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Subsystem'):
        with Cluster('Layer Management'):
            n1 = I0('Displays', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
            n5 = I0('Canvas 2D', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        with Cluster('Scriptables'):
            n7 = I1('Inputs')
            n8 = I0('Business Logic\nLayer', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        with Cluster('Infrastructure'):
            with Cluster('Runtime Data'):
                n2 = I0('Audio Handling', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
                with Cluster('Presentation Layer'):
                    n14 = I0('BroadcastChannel', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
                    n15 = I0('WebGPU Shaders', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
                    n16 = I0('Project Structure', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
                n17 = I0('File System\nContext', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 - Edge(label='imports', forward=True, reverse=True) - n17
    n8 - Edge(label='imports', forward=True, reverse=True) - n5
    n8 - Edge(label='uses', forward=True, reverse=True) - n14
    n8 - Edge(label='uses', forward=True, reverse=True) - n15
    n5 - Edge(label='uses', forward=True, reverse=True) - n15
    n17 - Edge(label='imports', forward=True, reverse=True) - n2
    n17 - Edge(label='imports', lhead='cluster_Presentation Layer', forward=True, reverse=True) - n14
    n2 - Edge(label='imports', lhead='cluster_Presentation Layer', forward=True, reverse=True) - n14
    n1 - Edge(label='uses', forward=True, reverse=True) - n14
    n1 - Edge(label='uses', forward=True, reverse=True) - n15
    n1 - Edge(label='uses', forward=True, reverse=True) - n16
    n17 - Edge(label='uses', forward=True, reverse=True) - n15
    n17 - Edge(label='uses', forward=True, reverse=True) - n14
