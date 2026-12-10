from diagrams import Diagram, Cluster, Edge, Node
from diagrams import Node as I0
with Diagram("", filename='view', outformat='png', show=False, direction='TB', graph_attr={'concentrate': 'true', 'pad': '0.4', 'splines': 'spline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Storage Layer'):
        n8 = I0('CRDT Engine', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n9 = I0('SQLite Engine', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Protocol Layer'):
        n2 = I0('IceFireDB-SQLProxy', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n3 = I0('IceFireDB-Redis-Proxy', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('Network Layer'):
        n4 = I0('IceFireDB-PubSub', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I0('P2P Networking', shape='box', style='rounded,filled', fillcolor='#E8F1FB', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n2 >> Edge(label='uses PubSub for\nmessaging') >> n4
    n2 >> Edge(label='uses Redis Proxy for\nKV sync') >> n3
    n2 >> Edge(label='uses P2P for\nnetworking') >> n10
    n2 >> Edge(label='uses SQLite for\nstorage') >> n9
    n3 >> Edge(label='uses PubSub for\nmessaging') >> n4
    n3 >> Edge(label='uses P2P for\nnetworking') >> n10
    n3 >> Edge(label='uses SQLite for\nstorage') >> n9
    n8 >> Edge(label='uses PubSub for\nconsistency', ltail='cluster_Storage Layer') >> n4
    n8 >> Edge(label='uses Redis Proxy for\nKV', ltail='cluster_Storage Layer') >> n3
    n8 >> Edge(label='uses SQL Proxy for SQL', ltail='cluster_Storage Layer') >> n2
    n8 >> Edge(label='uses PubSub for state\nsync') >> n4
    n8 >> Edge(label='uses Redis Proxy for\nKV sync') >> n3
