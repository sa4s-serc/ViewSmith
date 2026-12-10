from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import User as I0
from diagrams import Node as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('client'):
        n1 = I0('User')
        n2 = I1('Frontend\n(client/BTSdeck)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('backend'):
        n3 = I1('Auth Server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I1('API Gateway', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('Data-Sending\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I1('Data Pipeline', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I1('Spark Processing', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('databases'):
        n7 = I1('Cassandra', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I1('Redis', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I1('MySQL', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('external'):
        n9 = I1('Twitter API', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n1 >> Edge(label='A1. interacts with via\nweb frontend') >> n2
    n2 >> Edge(label='A2. authenticates with\n(JWT)') >> n3
    n2 >> Edge(label='A3. HTTP/REST and\nWebSocket') >> n4
    n4 >> Edge(label='A4. routes WebSocket\nconnections') >> n5
    n5 >> Edge(label='A5. serves tweet\nsearch results') >> n9
    n6 >> Edge(label='B1. consumes tweets\nvia Kafka') >> n9
    n6 >> Edge(label='B2. persists activity\ndata') >> n7
    n6 >> Edge(label='B3. reads/writes user\ndata') >> n11
    n8 >> Edge(label='C1. real-time trend\naggregation') >> n10
    n5 >> Edge(label='D1. caches trends') >> n10
    n3 >> Edge(label='E1. session cache') >> n10
    n2 >> Edge(label='F1. reads cached data') >> n10
    n8 >> Edge(label='G1. writes\ntrend/activity data') >> n7
    n8 >> Edge(label='G2. reads user data') >> n11
    n5 >> Edge(label='H1. reads user data') >> n11
    n4 >> Edge(label='I1. token validation\ncache') >> n10
    n3 >> Edge(label='J1. stores member\naccounts') >> n11
