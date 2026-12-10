from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('client'):
        n1 = I0('Browser (game\nclient)')
        n6 = I1('Three.js', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I1('Bower', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('server'):
        n2 = I1('WebServer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('Erlang Game Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('data'):
        n3 = I1('Global Room State', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('infrastructure'):
        n4 = I1('DNS / Load\nBalancer', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 - Edge(label='request to get address\nof WebServer', forward=True, reverse=True) - n4
    n4 - Edge(label='resolves address /\nload balances', forward=True, reverse=True) - n2
    n1 - Edge(label='fetches static assets\n(HTTP)', forward=True, reverse=True) - n2
    n1 - Edge(label='WebSocket join/create\nroom', forward=True, reverse=True) - n5
    n5 - Edge(label='shared state (rooms,\nplayers)', forward=True, reverse=True) - n3
    n1 - Edge(label='3D rendering library', forward=True, reverse=True) - n6
    n1 - Edge(label='installs client-side\nlibraries', forward=True, reverse=True) - n7
