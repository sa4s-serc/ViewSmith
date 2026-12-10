from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams.onprem.client import Client as I1
from diagrams import Node as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('LwM2M Client')
    n2 = I1('Anomaly Detection\nApp')
    n3 = I2('Smart Contracts', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I2('Blockchain Service', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('Web Management UI')
    n6 = I2('Evaluation/Test\nEnvironment', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I2('Leshan Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. reports sensor\ndata') >> n7
    n7 >> Edge(label='A2. forwards data') >> n2
    n2 >> Edge(label='A3. stores anomalies') >> n4
    n2 >> Edge(label='A4. checks anomalies') >> n3
    n2 >> Edge(label='A5. tests interactions') >> n6
    n5 >> Edge(label='B1. admin dashboard') >> n7
    n5 >> Edge(label='B2. manages blockchain') >> n4
    n5 >> Edge(label='B3. admin') >> n3
    n5 >> Edge(label='B4. tests') >> n6
    n6 >> Edge(label='B5. tests') >> n1
    n6 >> Edge(label='B6. tests') >> n2
