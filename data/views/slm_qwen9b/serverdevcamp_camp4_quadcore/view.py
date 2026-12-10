from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Client Layer'):
        n4 = I0('BTSDeck (Frontend)', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('User (Client)')
    with Cluster('Gateway & Auth Layer'):
        n3 = I0('AuthServer', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('API Gateway', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Ingestion Layer'):
        n1 = I0('DataPipeline', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Twitter API', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Processing Layer'):
        n2 = I0('DataTrendProcessing', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('DataSending', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Storage Layer'):
        n7 = I0('Cassandra Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('MySQL Database', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n11 = I0('Redis Cache', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I0('Kafka Queue', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='A1. initiates requests') >> n4
    n4 >> Edge(label='A2. routes client\nrequests') >> n9
    n9 >> Edge(label='A3. handles\nauth/session') >> n3
    n9 >> Edge(label='A4. manages data\ntransmission') >> n6
    n3 >> Edge(label='A5. stores user\nprofiles') >> n8
    n3 >> Edge(label='A6. manages active\nsessions') >> n11
    n6 >> Edge(label='A7. retrieves user\ndata') >> n8
    n6 >> Edge(label='A8. validates sessions') >> n11
    n1 >> Edge(label='B1. ingests raw tweets') >> n10
    n1 >> Edge(label='B2. buffers data\nstreams') >> n12
    n1 >> Edge(label='B3. stores raw tweet\ndata') >> n7
    n1 >> Edge(label='B4. stores metadata') >> n8
    n2 >> Edge(label='C1. consumes streams\nfor trends') >> n12
    n2 >> Edge(label='C2. caches trending\ndata') >> n11
    n2 >> Edge(label='C3. stores trend\nhistory') >> n7
    n2 >> Edge(label='C4. stores trend\nmetadata') >> n8
    n4 >> Edge(label='D1. subscribes to\nreal-time feed') >> n12
    n4 >> Edge(label='D2. fetches trending\ndata') >> n11
