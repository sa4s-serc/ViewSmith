from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Website', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Cloud Functions', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Database', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('External Systems', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Hardware Robot', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I0('Unity Simulation', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('CoppeliaSim\nSimulation', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('3D Components', shape='box', style='rounded,filled', fillcolor='#EDEDED', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='sends orders for\nprocessing') >> n2
    n1 >> Edge(label='uses voice input and\nGoogle APIs for add') >> n4
    n2 >> Edge(label='uses Google APIs for\norder processing') >> n4
    n2 >> Edge(label='reads and writes\norders and stock data') >> n3
    n5 >> Edge(label='receives tasks over\nWiFi') >> n4
    n5 >> Edge(label='behavior modeled in\nswarm simulation') >> n6
    n6 >> Edge(label='abstracts low-level\nrobot details') >> n7
    n8 >> Edge(label='CAD models used in\nrobot design') >> n5
    n8 >> Edge(label='CAD models used in\nsimulation') >> n7
