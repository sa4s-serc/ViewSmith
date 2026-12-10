from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.database import MySQL as I0
from diagrams.onprem.inmemory import Redis as I1
from diagrams.onprem.client import User as I2
from diagrams import Node as I3
from diagrams.onprem.database import InfluxDB as I4
from diagrams.onprem.network import Nginx as I5
from diagrams.aws.network import CloudFront as I6
from diagrams.k8s.controlplane import APIServer as I7
from diagrams.onprem.client import Client as I8
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Frontend Layer'):
        n4 = I2('User')
        n11 = I8('Web Client')
    with Cluster('Edge & Entry'):
        n7 = I5('Nginx Reverse\nProxy')
        n8 = I6('AWS CloudFront')
    with Cluster('Backend Services'):
        n9 = I7('API Server')
        n10 = I3('Socket Server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data & Storage'):
        n2 = I0('MySQL Database')
        n3 = I1('Redis Cache')
        n6 = I4('InfluxDB')
    with Cluster('Execution Infrastructure'):
        n5 = I3('Sandbox Execution\nEnvironment', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 >> Edge(label='A1. initiates session') >> n11
    n7 >> Edge(label='B1. routes traffic') >> n11
    n11 >> Edge(label='B2. sends HTTP\nrequests') >> n9
    n11 >> Edge(label='B3. establishes\nWebSocket') >> n10
    n9 >> Edge(label='B4. fetches project\ndata') >> n2
    n9 >> Edge(label='B5. caches\nsession/state') >> n3
    n9 >> Edge(label='B6. triggers code\nexecution') >> n5
    n10 >> Edge(label='B7. imports auth logic') >> n9
    n10 >> Edge(label='B8. syncs real-time\nstate') >> n3
    n10 >> Edge(label='B9. queries battle\nrecords') >> n2
    n9 >> Edge(label='B10. exports metrics') >> n6
    n9 >> Edge(label='B11. serves static\nassets') >> n8
    n10 >> Edge(label='B12. serves static\nassets') >> n8
