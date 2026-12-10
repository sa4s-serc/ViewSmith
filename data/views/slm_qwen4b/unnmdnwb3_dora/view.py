from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('External Data Sources'):
        n4 = I0('GitLab CI/CD', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('Prometheus', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Ingestion & Processing Layer'):
        n7 = I0('Ingestion Service', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Daos', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('Models', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Core Calculation Service'):
        n2 = I0('Dora Backend\nService', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('API & Access Layer'):
        n1 = I0('api_gateway', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data Persistence'):
        n3 = I0('MongoDB', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Deployment & Infrastructure'):
        n6 = I0('Kind Cluster', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n8 = I0('docker_compose', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 >> Edge(label='A1. push events') >> n7
    n5 >> Edge(label='B1. telemetry stream') >> n7
    n7 >> Edge(label='B2. invoke logic') >> n9
    n9 >> Edge(label='B3. apply schema') >> n10
    n7 >> Edge(label='B4. store raw data') >> n3
    n9 >> Edge(label='B5. persist processed') >> n3
    n2 >> Edge(label='C1. query metrics') >> n3
    n2 >> Edge(label='C2. fetch pipeline\nstatus') >> n4
    n2 >> Edge(label='C3. fetch incidents') >> n5
    n2 >> Edge(label='C4. register routes') >> n1
    n1 >> Edge(label='C5. auth token') >> n4
    n2 >> Edge(label='C6. test deploy') >> n6
    n8 >> Edge(label='D1. start db') >> n3
    n8 >> Edge(label='D2. start backend') >> n2
