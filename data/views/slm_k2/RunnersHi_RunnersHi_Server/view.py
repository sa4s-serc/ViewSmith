from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('client'):
        n2 = I1('Mobile Client\n(iOS/Android app)')
        n7 = I2('User')
    with Cluster('server'):
        n1 = I0('Express API Server', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Socket.io\nReal-Time Module', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Controllers (Auth,\nRecord, Ranking)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Auth API\n(login/register)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('data'):
        n3 = I0('MySQL Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('external'):
        n8 = I0('jsonwebtoken', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 >> Edge(label='1. runs, competes in\nreal-time races, views') >> n2
    n2 >> Edge(label='2. HTTP API calls') >> n1
    n2 >> Edge(label='3. uses business logic') >> n5
    n1 >> Edge(label='4. login/register\nendpoints') >> n6
    n6 >> Edge(label='5. JWT token\ngeneration') >> n8
    n1 >> Edge(label='6. socket.io\nintegration') >> n4
    n4 >> Edge(label='7. live run data\nstream') >> n2
    n1 >> Edge(label='8. routes to business\nlogic') >> n5
    n5 >> Edge(label='9. reads/writes users,\nruns, records') >> n3
