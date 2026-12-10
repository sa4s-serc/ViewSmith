from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client Layer'):
        n1 = I0('Web Frontend')
        n4 = I2('User')
    with Cluster('Infrastructure Layer'):
        n3 = I1('Nginx', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Application Layer'):
        n2 = I1('API Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Layer'):
        n7 = I1('State Store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Systems'):
        n5 = I1('Vulnerable Python\nServers', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I1('Vulnerable Target\nServers', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 >> Edge(label='A1. Initiates scanning\ntask') >> n1
    n1 >> Edge(label='A2. Retrieves session\ndata') >> n7
    n1 >> Edge(label='A3. Updates scan\nhistory') >> n7
    n1 >> Edge(label='A4. Sends payload\nconfiguration') >> n2
    n3 >> Edge(label='B1. Routes traffic\n(Reverse Proxy)') >> n2
    n2 >> Edge(label='B2. Executes\nvulnerability scan') >> n6
    n2 >> Edge(label='B3. Returns scan\nresults') >> n1
    n1 >> Edge(label='B4. Configures attack\nbased on target type') >> n5
