from diagrams import Diagram, Cluster, Edge, Node
from diagrams.onprem.client import Client as I0
from diagrams import Node as I1
from diagrams.onprem.client import User as I2
with Diagram("", filename='view', outformat='png', show=False, direction='LR', graph_attr={'pad': '0.4', 'splines': 'polyline', 'nodesep': '0.6', 'ranksep': '0.9', 'fontsize': '14', 'compound': 'true', 'newrank': 'true'}, edge_attr={"fontsize": "11", "fontcolor": "#33414E"}):
    pass
    with Cluster('Game Client'):
        n8 = I0('Client Browser')
    with Cluster('Web Server'):
        n9 = I1('Master', shape='box', style='rounded,filled', fillcolor='#E3F4EC', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n10 = I1('Slave Handler', shape='box', style='rounded,filled', fillcolor='#E6F4F8', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    with Cluster('External Service'):
        n11 = I1('Load Balancer', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
        n12 = I1('DNS', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n4 = I0('Client')
    n5 = I1('Global State', shape='box', style='rounded,filled', fillcolor='#FDF3E1', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n6 = I1('Erlang VM', shape='box', style='rounded,filled', fillcolor='#F7F7F7', color='#5B7FA6', fixedsize='false', width='1.6', height='0.6', labelloc='c', fontsize='13', margin='0.15,0.08')
    n7 = I2('Player')
    n8 - Edge(label='WebSocket\ncommunication', ltail='cluster_Game Client', lhead='cluster_Web Server', forward=True, reverse=True) - n9
    n8 - Edge(label='shared state access', ltail='cluster_Game Client', forward=True, reverse=True) - n5
    n8 - Edge(label='DNS resolution and\nload balancing', ltail='cluster_Game Client', forward=True, reverse=True) - n11
    n8 - Edge(label='WebSocket connection', lhead='cluster_Web Server', forward=True, reverse=True) - n9
    n8 - Edge(label='state initialization', forward=True, reverse=True) - n5
    n8 - Edge(label='DNS resolution', forward=True, reverse=True) - n11
    n9 - Edge(label='state coordination', forward=True, reverse=True) - n5
    n10 - Edge(label='state access', forward=True, reverse=True) - n5
    n11 - Edge(label='WebGL rendering', ltail='cluster_External Service', lhead='cluster_Web Server', forward=True, reverse=True) - n9
    n11 - Edge(label='DNS-based load\nbalancing', forward=True, reverse=True) - n12
    n11 - Edge(label='routing to WebServers', lhead='cluster_Web Server', forward=True, reverse=True) - n9
    n5 - Edge(label='state synchronization', lhead='cluster_Web Server', forward=True, reverse=True) - n9
    n7 - Edge(label='player state\nmanagement', forward=True, reverse=True) - n5
    n6 - Edge(label='fault-tolerant server\nruntime', lhead='cluster_Web Server', forward=True, reverse=True) - n9
