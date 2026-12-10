from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Dialog DA14531 Dev\nKit', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Nodle Cloud', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('Nodle Mobile App')
    n4 = I1('Python Script')
    n5 = I0('Nodle Beacon\nNetwork Diagram', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('SmartSnippets\nToolbox')
    n7 = I0('Data Store', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('DA14531 SDK')
    n1 - Edge(label='uses', forward=True, reverse=True) - n8
    n2 - Edge(label='uses', forward=True, reverse=True) - n8
    n5 - Edge(label='uses', forward=True, reverse=True) - n8
    n7 - Edge(label='uses', forward=True, reverse=True) - n8
    n4 - Edge(label='uses', forward=True, reverse=True) - n2
    n4 - Edge(label='uses', forward=True, reverse=True) - n5
    n3 - Edge(label='detects iBeacons and\nrelays', forward=True, reverse=True) - n2
    n5 - Edge(label='visualizes', forward=True, reverse=True) - n3
    n5 - Edge(label='visualizes', forward=True, reverse=True) - n1
    n5 - Edge(label='sends beacon data', forward=True, reverse=True) - n2
    n6 - Edge(label='flashing the device\nand writing firmware', decorate="true", forward=True, reverse=True) - n1
    n8 - Edge(label='provides tools and\nlibraries for', forward=True, reverse=True) - n6
