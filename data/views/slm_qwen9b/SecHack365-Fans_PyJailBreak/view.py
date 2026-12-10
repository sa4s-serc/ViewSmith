from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n2 = I1('Vulnerable Target\nEnvironment', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I1('SecHack365\nDocumentation\nService', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Scan State &\nPayloads Store', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Docker Compose Environment'):
        n1 = I0('PyJailBreak Web\nClient')
        n3 = I1('uWSGI Application\nServer', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I1('Nginx Reverse\nProxy', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I2('User')
    n8 >> Edge(label='1. initiates scan') >> n1
    n1 >> Edge(label='2. manages state') >> n6
    n1 >> Edge(label='3. executes scan') >> n2
    n1 >> Edge(label='4. references docs') >> n5
    n1 >> Edge(label='5. routes request') >> n3
    n1 >> Edge(label='6. traffic entry') >> n4
    n4 >> Edge(label='7. forwards traffic') >> n3
