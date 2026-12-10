from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
from diagrams.onprem.client import User as I1
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Cloud Function', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 = I0('Pub/Sub Log Topic', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I0('Message Handler', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('cloud_storage_bucket', shape='cylinder', style='rounded,filled', fillcolor='#FDF3E1', color='#A6865B', fixedsize='false', width='1.6', height='0.8', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 = I0('Log Sink', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I0('ai_platform_log_topic', shape='cds', style='rounded,filled', fillcolor='#FDE7E1', color='#A65B5B', fixedsize='false', width='1.6', height='0.7', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I0('Pub/Sub Publisher', shape='box', style='rounded,filled', fillcolor='#FFF6D6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n9 = I1('user_actor')
    n10 = I0('google_cloud_platform', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n11 = I0('ai_platform_training', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n5 >> Edge(label='A1. code link: Log\nSink uses Pub/Sub Log') >> n2
    n1 >> Edge(label='B1. code link: Cloud\nFunction uses Pub/Sub') >> n2
    n1 >> Edge(label='B2. code link: Cloud\nFunction uses cloud') >> n4
    n1 >> Edge(label='B3. code link: Cloud\nFunction uses ai') >> n7
    n1 >> Edge(label='B4. code link: Cloud\nFunction uses google') >> n10
    n1 >> Edge(label='B5. code link: Cloud\nFunction uses ai') >> n11
    n3 >> Edge(label='C1. code link: Message\nHandler uses Pub/Sub') >> n8
    n8 >> Edge(label='C2. code link: Pub/Sub\nPublisher uses Pub/') >> n2
    n3 >> Edge(label='C3. code link: Message\nHandler uses Pub/Sub') >> n9
    n8 >> Edge(label='C4. code link: Pub/Sub\nPublisher uses Pub/') >> n9
