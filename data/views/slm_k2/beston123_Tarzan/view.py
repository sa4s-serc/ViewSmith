from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    n1 = I0('Application Client\n(producer)')
    n2 = I1('Registry\n(ZooKeeper)', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n3 = I1('RocketMQ', shape='box', style='rounded,filled', fillcolor='#FDE7E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I1('MySQL', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Tarzan Server'):
        n7 = I1('RPC layer (Netty)', shape='box', style='rounded,filled', fillcolor='#F1F1E6', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Redis', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n8 = I2('User/Client\nApplication')
    n8 >> Edge(label='A1. triggers\ntransactional message…') >> n1
    n1 >> Edge(label='A2. sends transaction\nmessages to the Tarzan') >> n7
    n1 >> Edge(label='A3. registers with the\nregistry') >> n2
    n7 >> Edge(label='B1. proxies messages\nto the message queue', ltail='cluster_Tarzan Server') >> n3
    n7 >> Edge(label='B2. manages\ntransaction state', ltail='cluster_Tarzan Server') >> n6
    n7 >> Edge(label='B3. stores message and\ntransaction state', ltail='cluster_Tarzan Server') >> n4
    n1 >> Edge(label='C1. consumes messages\nfrom the queue') >> n3
    n1 >> Edge(label='C2. holds transaction\nstate for reliable') >> n6
    n1 >> Edge(label='C3. stores message and\ntransaction state') >> n4
