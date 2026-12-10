from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('NVMe ioctrl\nlibrary', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Test case and test\nsuite', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Common library', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('User / Test\ndeveloper')
    n5 = I0('NVMe device\n(/dev/nvme0)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('OS Driver + NVMe\nDevice', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 - Edge(label='ioctl interface', forward=True, reverse=True) - n6
    n1 - Edge(label='ioctl commands', forward=True, reverse=True) - n5
    n3 - Edge(label='imports', forward=True, reverse=True) - n1
    n3 - Edge(label='ioctl interface', forward=True, reverse=True) - n6
    n3 - Edge(label='ioctl commands', forward=True, reverse=True) - n5
    n2 - Edge(label='imports', forward=True, reverse=True) - n3
    n2 - Edge(label='ioctl interface', forward=True, reverse=True) - n6
    n2 - Edge(label='ioctl commands', forward=True, reverse=True) - n5
    n4 - Edge(label='runs via nosetests', forward=True, reverse=True) - n2
