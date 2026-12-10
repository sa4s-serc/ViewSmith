from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('DynamoDB', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I1('React App')
    n3 = I0('Lambda Functions', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Elasticsearch', shape='cylinder', style='rounded,filled', fillcolor='#FFFFFF', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I2('User')
    n6 = I2('Event Producer')
    n7 = I0('Content Provider', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Data Aggregation\nService', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I0('Auth Service', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n10 = I2('Event Consumer')
    n11 = I1('Survey')
    n12 = I1('Amplify Frontend')
    n13 = I0('Amazon Cognito', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n14 = I0('Frontend\nArchitecture', shape='box', style='rounded,filled', fillcolor='#FFFFFF', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='A1. imports (UI\nrendering)') >> n14
    n14 >> Edge(label='A2. uses\n(authentication)') >> n9
    n14 >> Edge(label='A3. uses (data\nfetching)') >> n7
    n14 >> Edge(label='A4. uses (persistence)') >> n1
    n14 >> Edge(label='A5. imports (backend\nprocessing)') >> n3
    n11 >> Edge(label='B1. imports (capturing\ninterests)') >> n14
    n12 >> Edge(label='C1. uses\n(authentication)') >> n9
    n12 >> Edge(label='C2. uses (data\nfetching)') >> n7
    n12 >> Edge(label='C3. uses (persistence)') >> n1
    n8 >> Edge(label='D1. uses (persistence)') >> n1
    n8 >> Edge(label='D2. uses (querying)') >> n4
    n8 >> Edge(label='D3. uses\n(authentication)') >> n9
    n12 >> Edge(label='E1. uses (data\nfetching)') >> n7
    n12 >> Edge(label='E2. uses (querying)') >> n4
    n2 >> Edge(label='F1. uses (querying)') >> n4
    n2 >> Edge(label='F2. uses\n(authentication)') >> n9
    n3 >> Edge(label='G1. uses (data\nfetching)') >> n7
    n11 >> Edge(label='H1. uses (data\nfetching)') >> n7
    n8 >> Edge(label='I1. uses (data\nfetching)') >> n7
    n8 >> Edge(label='I2. uses\n(authentication)') >> n13
    n12 >> Edge(label='J1. uses (querying)') >> n4
