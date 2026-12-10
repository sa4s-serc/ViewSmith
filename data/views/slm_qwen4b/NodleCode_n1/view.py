from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
from diagrams.onprem.client import Client as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Nodle Cloud')
    n2 = I1('Dialog DA14531\nDevelopment Kit', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I2('Nodle Mobile App')
    n4 = I2('getBeaconInformation\nScript')
    n5 = I1('Windows PC', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 - Edge(label='broadcasts iBeacon', forward=True, reverse=True) - n3
    n3 - Edge(label='relays data', forward=True, reverse=True) - n1
    n1 - Edge(label='provides API', forward=True, reverse=True) - n4
