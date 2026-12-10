from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('External Environment'):
        n8 = I1('AWS Account', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Infrastructure Layer'):
        n6 = I1('CDK Infrastructure\nStack', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('API Gateway Layer'):
        n2 = I1('AppSync GraphQL\nAPI', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Application Logic Layer'):
        n1 = I0('Next.js Client')
        n7 = I1('ReinventDemoAPI\nResolver', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Data & Messaging Layer'):
        n4 = I1('Amazon SNS Topic', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
        n5 = I1('DynamoDB', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Actors'):
        n3 = I2('Voters (BR, CM)')
    n3 >> Edge(label='A1. Initiates request') >> n1
    n1 >> Edge(label='A2. Sends GraphQL\nmutation') >> n2
    n2 >> Edge(label='A3. Routes to resolver') >> n7
    n7 >> Edge(label='A4. Persists vote data') >> n5
    n7 >> Edge(label='A5. Broadcasts vote\nevent') >> n4
    n6 >> Edge(label='B1. Deploys resources') >> n8
    n6 >> Edge(label='B2. Provisions topic') >> n4
    n6 >> Edge(label='B3. Deploys resolver') >> n7
    n6 >> Edge(label='B4. Provisions API') >> n2
