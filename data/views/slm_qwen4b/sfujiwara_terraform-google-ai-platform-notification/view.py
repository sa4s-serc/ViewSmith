from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Pub/Sub Log Topic', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Cloud Functions', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('AI Platform\nTraining', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Log Sink', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Cloud Storage\nBucket', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Stakeholders')
    n3 >> Edge(label='1. generates logs') >> n4
    n4 >> Edge(label='2. pushes logs') >> n1
    n1 >> Edge(label='3. delivers logs') >> n2
    n2 >> Edge(label='4. reads config/code') >> n5
    n2 >> Edge(label='5. checks state') >> n3
    n2 >> Edge(label='6. publishes status') >> n1
    n1 >> Edge(label='7. delivers message') >> n6
