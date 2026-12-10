from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import Client as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('client'):
        n2 = I1('Web app (Next.js)')
        n8 = I2('User')
    with Cluster('server'):
        n1 = I0('AppSync API', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('Lambda:\ntranslateMessage', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n4 = I0('Lambda:\npublishToSNS', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I0('SNS topic', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
        n6 = I0('DynamoDB', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('Lambda:\nsaveToDynamodb', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('infrastructure'):
        n7 = I0('CDK app', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('external'):
        n10 = I0('Vercel Platform', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 >> Edge(label='A1. submits vote via\nUI') >> n2
    n2 >> Edge(label='A2. GraphQL mutation') >> n1
    n1 >> Edge(label='A3. trigger resolver') >> n3
    n1 >> Edge(label='A4. trigger resolver') >> n9
    n3 >> Edge(label='A5. publish vote event') >> n5
    n9 >> Edge(label='A6. persist vote') >> n6
    n4 >> Edge(label='B1. publish vote event') >> n5
    n1 >> Edge(label='C1. triggers AppSync') >> n4
    n7 >> Edge(label='D1. deploys') >> n5
    n7 >> Edge(label='D2. deploys') >> n3
    n7 >> Edge(label='D3. deploys') >> n1
    n7 >> Edge(label='D4. references hosting') >> n10
