from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '1.0', 'ranksep': '1.4', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client Layer'):
        n2 = I0('BTSDeck (Frontend)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I1('User')
    with Cluster('Security & Access Layer'):
        n1 = I0('Auth Server', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('API Gateway', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Ingestion Layer'):
        n4 = I0('Data Pipeline', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Analytics Processing Layer'):
        n9 = I0('Spark Processing', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Services'):
        n8 = I0('Twitter API', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Storage Layer'):
        n5 = I0('Redis', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('Cassandra', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n7 = I0('MySQL Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 >> Edge(label='A1. initiates session') >> n2
    n2 >> Edge(label='A2. authenticates user') >> n1
    n1 >> Edge(label='A3. validates\ncredentials') >> n7
    n1 >> Edge(label='A4. manages sessions') >> n5
    n2 >> Edge(label='A5. consumes realtime\ndata') >> n5
    n2 >> Edge(label='A6. fetches raw tweets') >> n8
    n4 >> Edge(label='B1. ingests stream') >> n8
    n4 >> Edge(label='B2. stores trend\nhistory') >> n6
    n4 >> Edge(label='B3. syncs metadata') >> n7
    n9 >> Edge(label='C1. reads raw data') >> n6
    n9 >> Edge(label='C2. reads config') >> n7
    n9 >> Edge(label='C3. caches results') >> n5
    n3 >> Edge(label='D1. caches config') >> n5
    n3 >> Edge(label='D2. filters auth') >> n1
