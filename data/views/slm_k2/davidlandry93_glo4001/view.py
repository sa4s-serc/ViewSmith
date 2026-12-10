from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n3 = I1('WiFi Network', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Student side'):
        n1 = I0('Student Laptop')
        n4 = I1('robmob Python\nLibrary', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Robot side'):
        n2 = I1('Robot onboard\ncomputer\n(Kangaroo)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('Kobuki Robot', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I1('Potree point cloud\nviewer', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I1('Kobuki ROS Node\n(robmob.launch)', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 - Edge(label='connects to', forward=True, reverse=True) - n3
    n3 - Edge(label='wireless link', forward=True, reverse=True) - n2
    n1 - Edge(label='uses', forward=True, reverse=True) - n4
    n4 - Edge(label='websocket protocol', forward=True, reverse=True) - n2
    n7 - Edge(label='ROS communication', forward=True, reverse=True) - n5
    n5 - Edge(label='serves', forward=True, reverse=True) - n6
    n4 - Edge(label='uses', forward=True, reverse=True) - n6
    n4 - Edge(label='talks to', forward=True, reverse=True) - n5
    n4 - Edge(label='connects via', forward=True, reverse=True) - n3
