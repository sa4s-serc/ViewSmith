from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('LwM2M clients')
    n2 = I0('AnomalyDetectionApp')
    n3 = I1('Ethereum Ropsten\nnetwork with smart\ncontracts', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('MainAppBackEnd', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('MainAppFrontEnd')
    n6 = I2('Users')
    n7 = I1('Leshan Bootstrap\nServer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I1('Evaluation system', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. register and\nreport data') >> n7
    n1 >> Edge(label='A2. interact with\nblockchain') >> n3
    n2 >> Edge(label='B1. request data') >> n1
    n2 >> Edge(label='B2. fetch data') >> n7
    n4 >> Edge(label='C1. receive client\ndata') >> n7
    n4 >> Edge(label='C2. write anomaly\nrecords') >> n3
    n5 >> Edge(label='D1. view anomalies and\nclient status') >> n7
    n6 >> Edge(label='E1. interact with web\nmanagement UI') >> n5
    n8 >> Edge(label='F1. test backend') >> n4
    n8 >> Edge(label='F2. test clients') >> n1
    n8 >> Edge(label='F3. test blockchain\ninteractions') >> n3
    n8 >> Edge(label='F4. test bootstrap\nserver') >> n7
