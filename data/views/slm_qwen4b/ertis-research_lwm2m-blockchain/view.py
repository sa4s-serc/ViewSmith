from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('LwM2M Clients')
    n2 = I0('MainApp')
    n3 = I1('Blockchain Network', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('Leshan Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Anomaly Detection\nApp')
    n6 = I1('MainApp BackEnd', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I1('Smart Contracts', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. send telemetry') >> n4
    n4 >> Edge(label='A2. store anomaly') >> n3
    n4 >> Edge(label='A3. invoke contract') >> n7
    n2 >> Edge(label='B1. api request') >> n6
    n2 >> Edge(label='B2. verify transaction') >> n7
    n2 >> Edge(label='B3. query ledger') >> n3
    n5 >> Edge(label='C1. request analysis') >> n6
    n1 >> Edge(label='D1. shared data lib') >> n5
    n5 >> Edge(label='D2. shared data lib') >> n1
    n1 >> Edge(label='D3. direct api call') >> n6
    n1 >> Edge(label='D4. direct interaction') >> n7
